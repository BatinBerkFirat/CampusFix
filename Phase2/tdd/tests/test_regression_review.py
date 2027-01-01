"""Regression tests for post-review lifecycle, privacy and persistence rules."""
import sqlite3

import pytest

from thksolver.models.enums import IssueStatus
from thksolver.models.exceptions import AuthorizationError, InvalidStateTransitionError
from thksolver.repositories.sqlite_repo import SQLiteIssueRepository
from thksolver.services.issue_service import IssueService

def test_assignment_requires_open_status(issue_service):
    issue = issue_service.create_issue("USR-STU-01", "Room B204", "Projector is broken.")
    issue_service.assign_issue(issue.issue_id, "USR-FAC-01", "USR-TECH-01")
    with pytest.raises(InvalidStateTransitionError):
        issue_service.assign_issue(issue.issue_id, "USR-FAC-01", "USR-TECH-02")
    issue_service.update_status(issue.issue_id, "USR-TECH-01", IssueStatus.IN_PROGRESS)
    with pytest.raises(InvalidStateTransitionError):
        issue_service.assign_issue(issue.issue_id, "USR-FAC-01", "USR-TECH-02")
    saved = issue_service.get_issue_for_user(issue.issue_id, "USR-FAC-01")
    assert saved.status == IssueStatus.IN_PROGRESS
    assert saved.assigned_technician_id == "USR-TECH-01"
    assert len(saved.history) == 3

def test_admin_statistics_are_scoped_to_own_department(issue_service):
    issue_service.create_issue("USR-STU-01", "Room B204", "Projector is broken.")
    issue_service.create_issue("USR-STU-02", "Room E201", "Projector is broken.")
    assert issue_service.get_department_statistics("USR-ADM-01").total_issues == 1
    with pytest.raises(AuthorizationError):
        issue_service.get_department_statistics("USR-ADM-01", "Electrical Engineering")

def test_admin_cannot_access_private_issue_details(issue_service):
    for reporter in ("USR-STU-01", "USR-STU-02"):
        issue = issue_service.create_issue(reporter, "Room B204", "Projector is broken.")
        with pytest.raises(AuthorizationError):
            issue_service.get_issue_for_user(issue.issue_id, "USR-ADM-01")
    with pytest.raises(AuthorizationError):
        issue_service.get_my_issues("USR-ADM-01")

def test_non_reporter_cannot_create_issue(issue_service):
    for actor in ("USR-FAC-01", "USR-TECH-01", "USR-ADM-01"):
        with pytest.raises(AuthorizationError):
            issue_service.create_issue(actor, "Room B204", "Projector is broken.")

def test_sqlite_write_failure_rolls_back(tmp_path, user_repo):
    db_file = str(tmp_path / "rollback.db")
    repo = SQLiteIssueRepository(db_file)
    service = IssueService(repo, user_repo)
    existing = service.create_issue("USR-STU-01", "Room B204", "Projector is broken.")
    with sqlite3.connect(db_file) as conn:
        conn.execute("CREATE TRIGGER fail_insert AFTER INSERT ON issues BEGIN SELECT RAISE(ABORT, 'simulated failure'); END")
    with pytest.raises(sqlite3.IntegrityError, match="simulated failure"):
        service.create_issue("USR-STU-01", "Room B205", "A second projector is broken.")
    repo.close()
    reopened = SQLiteIssueRepository(db_file)
    assert reopened.count() == 1
    assert reopened.get_by_id(existing.issue_id).status == IssueStatus.OPEN
    reopened.close()
