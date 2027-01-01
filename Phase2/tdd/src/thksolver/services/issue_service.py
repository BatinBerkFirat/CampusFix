"""Core business logic service for ThkSolver facility issues (TDD Cycle 3 REFACTOR)."""
from datetime import datetime, timezone
from typing import Dict, FrozenSet, List, Optional
import uuid
import logging

from thksolver.models.enums import IssueCategory, IssuePriority, IssueStatus, UserRole
from thksolver.models.exceptions import (
    AuthorizationError,
    EntityNotFoundError,
    InvalidAssigneeError,
    InvalidStateTransitionError,
)
from thksolver.models.issue import (
    DepartmentStatistics,
    Issue,
    PhotoAttachment,
    StatusHistoryEntry,
)
from thksolver.models.user import User
from thksolver.repositories.base import IssueRepository, UserRepository
from thksolver.services.notification import NotificationService
from thksolver.services.validation import IssueValidator


logger = logging.getLogger(__name__)


class IssueService:
    """Orchestrates validated issue creation, assignment, lifecycle transitions, and reporting."""

    ALLOWED_TECHNICIAN_TRANSITIONS: Dict[IssueStatus, FrozenSet[IssueStatus]] = {
        IssueStatus.OPEN: frozenset(),
        IssueStatus.ASSIGNED: frozenset({IssueStatus.IN_PROGRESS}),
        IssueStatus.IN_PROGRESS: frozenset({IssueStatus.CLOSED}),
        IssueStatus.CLOSED: frozenset(),
    }

    def __init__(
        self,
        issue_repository: IssueRepository,
        user_repository: UserRepository,
        notification_service: Optional[NotificationService] = None,
    ) -> None:
        self._issue_repo = issue_repository
        self._user_repo = user_repository
        self._notifier = notification_service

    def create_issue(
        self,
        reporter_id: str,
        location: str,
        description: str,
        category: IssueCategory = IssueCategory.OTHER,
        photo: Optional[PhotoAttachment] = None,
    ) -> Issue:
        reporter = self._get_user_or_raise(reporter_id)
        if not reporter.can_report_issue():
            raise AuthorizationError("Only active Student/Staff accounts can submit issues.")

        cleaned_location = IssueValidator.validate_location(location)
        cleaned_description = IssueValidator.validate_description(description)
        validated_photo = IssueValidator.validate_photo(photo)

        priority = (
            IssuePriority.CRITICAL
            if category == IssueCategory.SAFETY_HAZARD
            else IssuePriority.NORMAL
        )
        now = datetime.now(timezone.utc)
        issue = Issue(
            issue_id=f"THK-{uuid.uuid4().hex[:8].upper()}",
            reporter_id=reporter.user_id,
            department=reporter.department,
            location=cleaned_location,
            description=cleaned_description,
            category=category,
            priority=priority,
            status=IssueStatus.OPEN,
            photo=validated_photo,
            created_at=now,
            updated_at=now,
        )
        self._append_history(
            issue, None, IssueStatus.OPEN, reporter.user_id, now, "Issue submitted."
        )
        return self._issue_repo.save(issue)

    def assign_issue(self, issue_id: str, actor_id: str, technician_id: str) -> Issue:
        actor = self._get_user_or_raise(actor_id)
        if not actor.can_assign_issue():
            raise AuthorizationError("Only Facilities Office staff can assign issues.")

        issue = self._get_issue_or_raise(issue_id)
        self._assert_open_for_assignment(issue.status)

        assignee = self._validate_active_technician(technician_id)
        now = datetime.now(timezone.utc)
        previous_status = issue.status
        issue.assigned_technician_id = assignee.user_id
        issue.status = IssueStatus.ASSIGNED
        issue.updated_at = now
        self._append_history(
            issue,
            previous_status,
            IssueStatus.ASSIGNED,
            actor.user_id,
            now,
            f"Assigned to technician {assignee.user_id}.",
        )
        saved = self._issue_repo.save(issue)
        self._notify(
            recipient_id=assignee.user_id,
            subject=f"New issue assigned: {saved.issue_id}",
            body=f"Location: {saved.location} ({saved.priority.value})",
            issue_id=saved.issue_id,
        )
        return saved

    def update_status(
        self,
        issue_id: str,
        actor_id: str,
        new_status: IssueStatus,
        resolution_note: Optional[str] = None,
    ) -> Issue:
        actor = self._get_user_or_raise(actor_id)
        issue = self._get_issue_or_raise(issue_id)

        if (
            not actor.can_update_assigned_issue()
            or issue.assigned_technician_id != actor.user_id
        ):
            raise AuthorizationError(
                "Only the assigned technician may update this issue's status."
            )

        self._assert_valid_transition(issue.status, new_status)

        now = datetime.now(timezone.utc)
        previous_status = issue.status
        note_text = f"Status changed to {new_status.value}."

        if new_status == IssueStatus.CLOSED:
            cleaned_note = IssueValidator.validate_resolution_note(resolution_note)
            issue.resolution_note = cleaned_note
            issue.closed_at = now
            note_text = cleaned_note

        issue.status = new_status
        issue.updated_at = now
        self._append_history(
            issue, previous_status, new_status, actor.user_id, now, note_text
        )
        saved = self._issue_repo.save(issue)
        self._notify(
            recipient_id=saved.reporter_id,
            subject=f"Issue {saved.issue_id} updated: {saved.status.value}",
            body=note_text,
            issue_id=saved.issue_id,
        )
        return saved

    def get_my_issues(self, actor_id: str) -> List[Issue]:
        actor = self._get_user_or_raise(actor_id)
        if not actor.can_report_issue():
            raise AuthorizationError("Only active Student/Staff may view their own reports.")
        return self._issue_repo.list_by_reporter(actor.user_id)

    def get_open_issues(self, actor_id: str) -> List[Issue]:
        """Return the OPEN triage queue to active Facilities Office staff."""
        actor = self._get_user_or_raise(actor_id)
        if not actor.can_assign_issue():
            raise AuthorizationError("Only active Facilities Office staff may view open issues.")
        issues = [issue for issue in self._issue_repo.list_all()
                  if issue.status == IssueStatus.OPEN]
        return self._ordered_queue(issues)

    def get_technician_queue(self, actor_id: str) -> List[Issue]:
        """Return only the logged-in active technician's unfinished assignments."""
        actor = self._get_user_or_raise(actor_id)
        if not actor.can_update_assigned_issue():
            raise AuthorizationError("Only active Technicians may view their assigned queue.")
        issues = [issue for issue in self._issue_repo.list_by_technician(actor.user_id)
                  if issue.status in (IssueStatus.ASSIGNED, IssueStatus.IN_PROGRESS)]
        return self._ordered_queue(issues)

    @staticmethod
    def _ordered_queue(issues: List[Issue]) -> List[Issue]:
        return sorted(issues, key=lambda issue: (
            issue.priority != IssuePriority.CRITICAL, issue.created_at, issue.issue_id
        ))

    def get_issue_for_user(self, issue_id: str, actor_id: str) -> Issue:
        actor = self._get_user_or_raise(actor_id)
        issue = self._get_issue_or_raise(issue_id)
        if not self._can_view_issue(actor, issue):
            raise AuthorizationError("User is not authorized to view this issue.")
        return issue

    def get_department_statistics(
        self, actor_id: str, department: Optional[str] = None
    ) -> DepartmentStatistics:
        actor = self._get_user_or_raise(actor_id)
        if not actor.can_view_statistics():
            raise AuthorizationError("Only Administrators may view department statistics.")

        department = self._statistics_department(actor, department)
        issues = self._issue_repo.list_all(department=department)
        counts: Dict[str, int] = {status.value: 0 for status in IssueStatus}
        resolution_hours: List[float] = []

        for issue in issues:
            counts[issue.status.value] += 1
            if issue.closed_at is not None:
                delta_hours = (issue.closed_at - issue.created_at).total_seconds() / 3600.0
                resolution_hours.append(max(delta_hours, 0.0))

        avg_hours = (
            round(sum(resolution_hours) / len(resolution_hours), 2)
            if resolution_hours
            else None
        )
        return DepartmentStatistics(
            department=department,
            total_issues=len(issues),
            counts_by_status=counts,
            average_resolution_hours=avg_hours,
        )

    @staticmethod
    def _statistics_department(actor: User, requested: Optional[str]) -> str:
        if requested is not None and requested != actor.department:
            raise AuthorizationError("Administrators may view only their own department.")
        return actor.department

    @staticmethod
    def _can_view_issue(actor: User, issue: Issue) -> bool:
        if not actor.is_active:
            return False
        if actor.role == UserRole.FACILITIES_STAFF:
            return True
        if actor.role == UserRole.TECHNICIAN:
            return issue.assigned_technician_id == actor.user_id
        return actor.can_report_issue() and issue.reporter_id == actor.user_id

    @staticmethod
    def _assert_open_for_assignment(status: IssueStatus) -> None:
        if status != IssueStatus.OPEN:
            raise InvalidStateTransitionError("Only OPEN issues may be assigned.")

    @classmethod
    def _assert_valid_transition(
        cls, current_status: IssueStatus, target_status: IssueStatus
    ) -> None:
        allowed = cls.ALLOWED_TECHNICIAN_TRANSITIONS.get(current_status, frozenset())
        if target_status not in allowed:
            raise InvalidStateTransitionError(
                f"Transition from {current_status.value} to {target_status.value} is not allowed."
            )

    def _get_user_or_raise(self, user_id: str) -> User:
        user = self._user_repo.get_by_id(user_id)
        if user is None:
            raise EntityNotFoundError(f"User '{user_id}' not found.")
        return user

    def _get_issue_or_raise(self, issue_id: str) -> Issue:
        issue = self._issue_repo.get_by_id(issue_id)
        if issue is None:
            raise EntityNotFoundError(f"Issue '{issue_id}' not found.")
        return issue

    def _validate_active_technician(self, technician_id: str) -> User:
        assignee = self._user_repo.get_by_id(technician_id)
        if (
            assignee is None
            or assignee.role != UserRole.TECHNICIAN
            or not assignee.is_active
        ):
            raise InvalidAssigneeError(
                f"Assignee '{technician_id}' must be an active Technician."
            )
        return assignee

    @staticmethod
    def _append_history(
        issue: Issue,
        from_status: Optional[IssueStatus],
        to_status: IssueStatus,
        changed_by_id: str,
        timestamp: datetime,
        note: str,
    ) -> None:
        issue.history.append(
            StatusHistoryEntry(
                from_status=from_status,
                to_status=to_status,
                changed_by_id=changed_by_id,
                timestamp=timestamp,
                note=note,
            )
        )

    def _notify(self, recipient_id: str, subject: str, body: str, issue_id: str) -> None:
        if self._notifier is None:
            return
        try:
            self._notifier.notify(
                recipient_id=recipient_id,
                subject=subject,
                body=body,
                issue_id=issue_id,
            )
        except Exception as exc:
            # Delivery is best-effort after the issue and its history have committed.
            # Do not expose recipient, message contents or transport credentials.
            logger.warning(
                "Notification delivery failed for issue %s (%s)",
                issue_id, type(exc).__name__
            )
