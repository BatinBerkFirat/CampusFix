"""Follow-up regression tests for notification, photo privacy and queue access."""
import smtplib
import logging

import pytest

from thksolver.models.enums import IssueCategory, IssueStatus
from thksolver.models.exceptions import AuthorizationError, InvalidStateTransitionError, ValidationError
from thksolver.models.issue import PhotoAttachment
from thksolver.repositories.in_memory import InMemoryIssueRepository
from thksolver.repositories.sqlite_repo import SQLiteIssueRepository
from thksolver.services.issue_service import IssueService
from thksolver.services.notification import NotificationService


class FailingNotificationService(NotificationService):
    def notify(self, recipient_id, subject, body, issue_id):
        raise smtplib.SMTPException("Simulated transport failure")


def test_assignment_survives_notification_failure(issue_repo, user_repo, caplog):
    service = IssueService(issue_repo, user_repo, FailingNotificationService())
    issue = service.create_issue("USR-STU-01", "Room B204", "Projector is broken.")
    with caplog.at_level(logging.WARNING):
        assigned = service.assign_issue(issue.issue_id, "USR-FAC-01", "USR-TECH-01")
    assert assigned.status == IssueStatus.ASSIGNED
    assert issue_repo.get_by_id(issue.issue_id).assigned_technician_id == "USR-TECH-01"
    assert len(issue_repo.get_by_id(issue.issue_id).history) == 2
    assert "Notification delivery failed" in caplog.text
    assert issue.issue_id in caplog.text


def test_status_update_survives_notification_failure(issue_repo, user_repo, caplog):
    service = IssueService(issue_repo, user_repo, FailingNotificationService())
    issue = service.create_issue("USR-STU-01", "Room B204", "Projector is broken.")
    service.assign_issue(issue.issue_id, "USR-FAC-01", "USR-TECH-01")
    with caplog.at_level(logging.WARNING):
        service.update_status(issue.issue_id, "USR-TECH-01", IssueStatus.IN_PROGRESS)
        closed = service.update_status(issue.issue_id, "USR-TECH-01", IssueStatus.CLOSED, "Repair complete.")
    assert closed.status == IssueStatus.CLOSED
    assert issue_repo.get_by_id(issue.issue_id).resolution_note == "Repair complete."
    assert len(issue_repo.get_by_id(issue.issue_id).history) == 4
    assert "Notification delivery failed" in caplog.text


@pytest.mark.parametrize("flag", [{}, {"exif_stripped": "true"}], ids=["missing", "not-boolean"])
def test_unverified_photo_is_rejected(issue_service, issue_repo, flag):
    photo = PhotoAttachment("test.jpg", "image/jpeg", 3000, "demo/test.jpg", **flag)
    with pytest.raises(ValidationError, match="EXIF"):
        issue_service.create_issue("USR-STU-01", "Room B204", "Projector is broken.", photo=photo)
    assert issue_repo.count() == 0


def assert_queues(service, user_repo):
    first = service.create_issue("USR-STU-01", "Room B204", "Projector is broken.")
    critical = service.create_issue("USR-STU-02", "Room E201", "Exposed electrical wire.", IssueCategory.SAFETY_HAZARD)
    other = service.create_issue("USR-STU-01", "Room B205", "Second broken projector.")
    service.assign_issue(other.issue_id, "USR-FAC-01", "USR-TECH-02")
    assert [i.issue_id for i in service.get_open_issues("USR-FAC-01")] == [critical.issue_id, first.issue_id]
    service.assign_issue(first.issue_id, "USR-FAC-01", "USR-TECH-01")
    service.update_status(first.issue_id, "USR-TECH-01", IssueStatus.IN_PROGRESS)
    assert [i.issue_id for i in service.get_technician_queue("USR-TECH-01")] == [first.issue_id]
    assert [i.issue_id for i in service.get_technician_queue("USR-TECH-02")] == [other.issue_id]
    for actor in ("USR-STU-01", "USR-TECH-01", "USR-ADM-01"):
        with pytest.raises(AuthorizationError):
            service.get_open_issues(actor)
    for actor in ("USR-STU-01", "USR-FAC-01", "USR-ADM-01", "USR-TECH-INACTIVE"):
        with pytest.raises(AuthorizationError):
            service.get_technician_queue(actor)
    facilities = user_repo.get_by_id("USR-FAC-01")
    facilities.is_active = False
    user_repo.save(facilities)
    with pytest.raises(AuthorizationError):
        service.get_open_issues("USR-FAC-01")
    service.update_status(first.issue_id, "USR-TECH-01", IssueStatus.CLOSED, "Repair complete.")
    assert service.get_technician_queue("USR-TECH-01") == []


def test_queues_in_memory(user_repo):
    assert_queues(IssueService(InMemoryIssueRepository(), user_repo), user_repo)


def test_queues_sqlite(tmp_path, user_repo):
    repo = SQLiteIssueRepository(str(tmp_path / "queues.db"))
    try:
        assert_queues(IssueService(repo, user_repo), user_repo)
    finally:
        repo.close()


def test_open_cannot_jump_directly_to_in_progress():
    with pytest.raises(InvalidStateTransitionError):
        IssueService._assert_valid_transition(IssueStatus.OPEN, IssueStatus.IN_PROGRESS)
