"""TDD Test Suite for ThkSolver Issue Lifecycle & Role-Based Safety Rules."""
import pytest

from thksolver.models.enums import IssueCategory, IssuePriority, IssueStatus
from thksolver.models.exceptions import (
    AuthorizationError,
    EntityNotFoundError,
    InvalidAssigneeError,
    InvalidStateTransitionError,
    ValidationError,
)
from thksolver.models.issue import PhotoAttachment
from thksolver.repositories.in_memory import InMemoryIssueRepository
from thksolver.services.issue_service import IssueService
from thksolver.services.notification import InMemoryNotificationService


# =============================================================================
# TDD CYCLE 1: Issue Creation, Input Validation & Zero Partial-Save Guarantee
# Requirements: F1, F2, N4
# =============================================================================

def test_create_issue_with_valid_data_generates_unique_id_and_open_status(
    issue_service: IssueService,
    issue_repo: InMemoryIssueRepository,
) -> None:
    issue_1 = issue_service.create_issue(
        reporter_id="USR-STU-01",
        location="Engineering Building - Room B204",
        description="Air conditioner is leaking water onto the power strip.",
        category=IssueCategory.HVAC,
    )
    issue_2 = issue_service.create_issue(
        reporter_id="USR-STU-01",
        location="Engineering Building - Lab L102",
        description="Ceiling projector does not power on.",
        category=IssueCategory.AV_EQUIPMENT,
    )

    assert issue_1.issue_id.startswith("THK-")
    assert issue_1.issue_id != issue_2.issue_id
    assert issue_1.status == IssueStatus.OPEN
    assert issue_1.department == "Computer Engineering"
    assert issue_repo.count() == 2


def test_create_issue_with_valid_optional_photo(issue_service: IssueService) -> None:
    photo = PhotoAttachment(
        filename="leaking_tap.jpg",
        content_type="image/jpeg",
        size_bytes=840_000,
        storage_key="uploads/2026/leaking_tap_clean.jpg",
        exif_stripped=True,
    )
    issue = issue_service.create_issue(
        reporter_id="USR-STU-01",
        location="Library - 2nd Floor Restroom",
        description="Sink faucet leaks continuously.",
        category=IssueCategory.PLUMBING,
        photo=photo,
    )

    assert issue.photo is not None
    assert issue.photo.filename == "leaking_tap.jpg"
    assert issue.photo.exif_stripped is True


def test_create_issue_rejects_empty_location_without_partial_save(
    issue_service: IssueService,
    issue_repo: InMemoryIssueRepository,
) -> None:
    with pytest.raises(ValidationError, match="Location"):
        issue_service.create_issue(
            reporter_id="USR-STU-01",
            location="   ",
            description="Projector bulb burnt out.",
            category=IssueCategory.AV_EQUIPMENT,
        )
    assert issue_repo.count() == 0


def test_create_issue_rejects_short_or_empty_description_without_partial_save(
    issue_service: IssueService,
    issue_repo: InMemoryIssueRepository,
) -> None:
    with pytest.raises(ValidationError, match="Description"):
        issue_service.create_issue(
            reporter_id="USR-STU-01",
            location="Science Hall - Room 105",
            description="  ",
            category=IssueCategory.ELECTRICAL,
        )
    assert issue_repo.count() == 0


def test_create_issue_rejects_invalid_photo_type_or_oversized_file(
    issue_service: IssueService,
    issue_repo: InMemoryIssueRepository,
) -> None:
    bad_photo = PhotoAttachment(
        filename="script.exe",
        content_type="application/octet-stream",
        size_bytes=12_000_000,
        storage_key="uploads/bad",
        exif_stripped=False,
    )
    with pytest.raises(ValidationError, match="Photo"):
        issue_service.create_issue(
            reporter_id="USR-STU-01",
            location="Main Hall - Corridor 1",
            description="Exposed electrical wiring near notice board.",
            category=IssueCategory.SAFETY_HAZARD,
            photo=bad_photo,
        )
    assert issue_repo.count() == 0


def test_create_issue_rejects_oversized_photo_and_unstripped_exif_metadata(
    issue_service: IssueService,
    issue_repo: InMemoryIssueRepository,
) -> None:
    oversized_jpeg = PhotoAttachment(
        filename="raw_camera.jpg",
        content_type="image/jpeg",
        size_bytes=6 * 1024 * 1024,
        storage_key="uploads/oversized.jpg",
        exif_stripped=True,
    )
    with pytest.raises(ValidationError, match="5 MB"):
        issue_service.create_issue(
            reporter_id="USR-STU-01",
            location="Engineering Building - Room B204",
            description="Projector mounting bracket is loose above podium.",
            photo=oversized_jpeg,
        )

    unstripped_jpeg = PhotoAttachment(
        filename="gps_tagged.jpg",
        content_type="image/jpeg",
        size_bytes=250_000,
        storage_key="uploads/unstripped.jpg",
        exif_stripped=False,
    )
    with pytest.raises(ValidationError, match="EXIF"):
        issue_service.create_issue(
            reporter_id="USR-STU-01",
            location="Engineering Building - Room B204",
            description="Projector mounting bracket is loose above podium.",
            photo=unstripped_jpeg,
        )
    assert issue_repo.count() == 0


def test_create_issue_rejects_overlong_location_or_description_without_partial_save(
    issue_service: IssueService,
    issue_repo: InMemoryIssueRepository,
) -> None:
    with pytest.raises(ValidationError, match="200"):
        issue_service.create_issue(
            reporter_id="USR-STU-01",
            location="B" * 201,
            description="Valid facility issue description for boundary test.",
        )
    with pytest.raises(ValidationError, match="2000"):
        issue_service.create_issue(
            reporter_id="USR-STU-01",
            location="Main Library - Floor 2",
            description="D" * 2001,
        )
    assert issue_repo.count() == 0


def test_safety_hazard_category_automatically_sets_critical_priority(
    issue_service: IssueService,
) -> None:
    issue = issue_service.create_issue(
        reporter_id="USR-STU-01",
        location="Chemistry Lab - Room C101",
        description="Sparking wall outlet next to sink.",
        category=IssueCategory.SAFETY_HAZARD,
    )
    assert issue.priority == IssuePriority.CRITICAL


# =============================================================================
# TDD CYCLE 2: Role-Based Issue Assignment & Technician Eligibility
# Requirements: F4, N1
# =============================================================================

def test_facilities_staff_can_assign_open_issue_to_active_technician(
    issue_service: IssueService,
    notifier: InMemoryNotificationService,
) -> None:
    issue = issue_service.create_issue(
        reporter_id="USR-STU-01",
        location="Engineering Building - Room B204",
        description="Air conditioner is blowing warm air.",
        category=IssueCategory.HVAC,
    )

    assigned = issue_service.assign_issue(
        issue_id=issue.issue_id,
        actor_id="USR-FAC-01",
        technician_id="USR-TECH-01",
    )

    assert assigned.status == IssueStatus.ASSIGNED
    assert assigned.assigned_technician_id == "USR-TECH-01"
    assert len(assigned.history) == 2
    assert any(m.recipient_id == "USR-TECH-01" for m in notifier.sent_messages)


def test_student_cannot_assign_issue(issue_service: IssueService) -> None:
    issue = issue_service.create_issue(
        reporter_id="USR-STU-01",
        location="Main Library - Desk 14",
        description="Reading lamp flickers intermittently.",
        category=IssueCategory.ELECTRICAL,
    )

    with pytest.raises(AuthorizationError, match="Facilities Office"):
        issue_service.assign_issue(
            issue_id=issue.issue_id,
            actor_id="USR-STU-01",
            technician_id="USR-TECH-01",
        )


def test_assignment_rejects_non_technician_or_inactive_technician(
    issue_service: IssueService,
) -> None:
    issue = issue_service.create_issue(
        reporter_id="USR-STU-01",
        location="Auditorium - Stage Left",
        description="Microphone jack is loose and produces loud hum.",
        category=IssueCategory.AV_EQUIPMENT,
    )

    with pytest.raises(InvalidAssigneeError, match="active Technician"):
        issue_service.assign_issue(
            issue_id=issue.issue_id,
            actor_id="USR-FAC-01",
            technician_id="USR-STU-02",
        )

    with pytest.raises(InvalidAssigneeError, match="active Technician"):
        issue_service.assign_issue(
            issue_id=issue.issue_id,
            actor_id="USR-FAC-01",
            technician_id="USR-TECH-INACTIVE",
        )


def test_assign_nonexistent_issue_raises_not_found(issue_service: IssueService) -> None:
    with pytest.raises(EntityNotFoundError, match="THK-MISSING"):
        issue_service.assign_issue(
            issue_id="THK-MISSING",
            actor_id="USR-FAC-01",
            technician_id="USR-TECH-01",
        )


# =============================================================================
# TDD CYCLE 3: Controlled Lifecycle Transitions & Technician Ownership Rules
# Requirements: F5, N1 (Real-Risk Rule: Preventing Unauthorized/Silent Closures)
# =============================================================================

def test_assigned_technician_follows_valid_lifecycle_to_closed(
    issue_service: IssueService,
    notifier: InMemoryNotificationService,
) -> None:
    issue = issue_service.create_issue(
        reporter_id="USR-STU-01",
        location="Engineering Building - Room B204",
        description="Air conditioner drainage pipe is blocked.",
        category=IssueCategory.HVAC,
    )
    issue_service.assign_issue(issue.issue_id, "USR-FAC-01", "USR-TECH-01")

    in_progress = issue_service.update_status(
        issue_id=issue.issue_id,
        actor_id="USR-TECH-01",
        new_status=IssueStatus.IN_PROGRESS,
    )
    assert in_progress.status == IssueStatus.IN_PROGRESS

    closed = issue_service.update_status(
        issue_id=issue.issue_id,
        actor_id="USR-TECH-01",
        new_status=IssueStatus.CLOSED,
        resolution_note="Cleared drainage line and tested cooling for 15 minutes.",
    )
    assert closed.status == IssueStatus.CLOSED
    assert closed.closed_at is not None
    assert "Cleared drainage line" in (closed.resolution_note or "")
    assert len(closed.history) == 4
    assert any(m.recipient_id == "USR-STU-01" for m in notifier.sent_messages)


def test_cannot_skip_directly_from_assigned_or_open_to_closed(
    issue_service: IssueService,
) -> None:
    issue = issue_service.create_issue(
        reporter_id="USR-STU-01",
        location="Chemistry Lab - Room C101",
        description="Exposed live wire near fume hood switch.",
        category=IssueCategory.SAFETY_HAZARD,
    )
    issue_service.assign_issue(issue.issue_id, "USR-FAC-01", "USR-TECH-02")

    with pytest.raises(InvalidStateTransitionError, match="Transition"):
        issue_service.update_status(
            issue_id=issue.issue_id,
            actor_id="USR-TECH-02",
            new_status=IssueStatus.CLOSED,
            resolution_note="Attempted direct close without starting work.",
        )


def test_unassigned_technician_or_student_cannot_update_status(
    issue_service: IssueService,
) -> None:
    issue = issue_service.create_issue(
        reporter_id="USR-STU-01",
        location="Engineering Building - Room B101",
        description="Broken door latch prevents classroom lock.",
        category=IssueCategory.STRUCTURAL,
    )
    issue_service.assign_issue(issue.issue_id, "USR-FAC-01", "USR-TECH-01")

    with pytest.raises(AuthorizationError, match="assigned technician"):
        issue_service.update_status(
            issue_id=issue.issue_id,
            actor_id="USR-TECH-02",
            new_status=IssueStatus.IN_PROGRESS,
        )

    with pytest.raises(AuthorizationError, match="assigned technician"):
        issue_service.update_status(
            issue_id=issue.issue_id,
            actor_id="USR-STU-01",
            new_status=IssueStatus.IN_PROGRESS,
        )


def test_closing_issue_requires_non_empty_resolution_note(
    issue_service: IssueService,
) -> None:
    issue = issue_service.create_issue(
        reporter_id="USR-STU-01",
        location="Physics Lab - Room P202",
        description="Gas shutoff valve handle is stiff and leaking.",
        category=IssueCategory.SAFETY_HAZARD,
    )
    issue_service.assign_issue(issue.issue_id, "USR-FAC-01", "USR-TECH-01")
    issue_service.update_status(issue.issue_id, "USR-TECH-01", IssueStatus.IN_PROGRESS)

    with pytest.raises(ValidationError, match="resolution note"):
        issue_service.update_status(
            issue_id=issue.issue_id,
            actor_id="USR-TECH-01",
            new_status=IssueStatus.CLOSED,
            resolution_note="  ",
        )


def test_closed_issue_cannot_transition_back_to_in_progress(
    issue_service: IssueService,
) -> None:
    issue = issue_service.create_issue(
        reporter_id="USR-STU-01",
        location="Library - Study Room 3",
        description="Ceiling light flickers continuously.",
        category=IssueCategory.ELECTRICAL,
    )
    issue_service.assign_issue(issue.issue_id, "USR-FAC-01", "USR-TECH-02")
    issue_service.update_status(issue.issue_id, "USR-TECH-02", IssueStatus.IN_PROGRESS)
    issue_service.update_status(
        issue.issue_id,
        "USR-TECH-02",
        IssueStatus.CLOSED,
        resolution_note="Replaced LED driver unit and verified output.",
    )

    with pytest.raises(InvalidStateTransitionError, match="Transition"):
        issue_service.update_status(
            issue_id=issue.issue_id,
            actor_id="USR-TECH-02",
            new_status=IssueStatus.IN_PROGRESS,
        )


# =============================================================================
# TDD CYCLE 4: Privacy-Scoped Report Access & Administrator Statistics
# Requirements: F3, F6, N1
# =============================================================================

def test_reporter_can_view_only_their_own_reports_and_cannot_access_others(
    issue_service: IssueService,
) -> None:
    issue_a = issue_service.create_issue(
        reporter_id="USR-STU-01",
        location="Engineering Building - Room B104",
        description="Whiteboard marker tray detached from wall.",
        category=IssueCategory.STRUCTURAL,
    )
    issue_b = issue_service.create_issue(
        reporter_id="USR-STU-02",
        location="Electrical Building - Lab E201",
        description="Oscilloscope bench outlet has no power.",
        category=IssueCategory.ELECTRICAL,
    )

    my_issues = issue_service.get_my_issues("USR-STU-01")
    assert [i.issue_id for i in my_issues] == [issue_a.issue_id]

    fetched = issue_service.get_issue_for_user(issue_a.issue_id, "USR-STU-01")
    assert fetched.issue_id == issue_a.issue_id

    with pytest.raises(AuthorizationError, match="not authorized"):
        issue_service.get_issue_for_user(issue_b.issue_id, "USR-STU-01")


def test_administrator_can_view_department_statistics(
    issue_service: IssueService,
) -> None:
    issue_1 = issue_service.create_issue(
        reporter_id="USR-STU-01",
        location="Engineering Building - Room B204",
        description="Air conditioner filter rattles loudly.",
        category=IssueCategory.HVAC,
    )
    issue_2 = issue_service.create_issue(
        reporter_id="USR-STU-01",
        location="Engineering Building - Room B205",
        description="Projector HDMI port has bent pins.",
        category=IssueCategory.AV_EQUIPMENT,
    )
    issue_service.assign_issue(issue_1.issue_id, "USR-FAC-01", "USR-TECH-01")
    issue_service.update_status(issue_1.issue_id, "USR-TECH-01", IssueStatus.IN_PROGRESS)
    issue_service.update_status(
        issue_1.issue_id,
        "USR-TECH-01",
        IssueStatus.CLOSED,
        resolution_note="Secured filter bracket and tested airflow.",
    )

    stats = issue_service.get_department_statistics(
        actor_id="USR-ADM-01",
        department="Computer Engineering",
    )

    assert stats.total_issues == 2
    assert stats.counts_by_status["OPEN"] == 1
    assert stats.counts_by_status["CLOSED"] == 1
    assert stats.average_resolution_hours is not None
    assert stats.average_resolution_hours >= 0.0
    assert issue_2.status == IssueStatus.OPEN


def test_non_administrator_cannot_view_department_statistics(
    issue_service: IssueService,
) -> None:
    with pytest.raises(AuthorizationError, match="Administrators"):
        issue_service.get_department_statistics(actor_id="USR-STU-01")
