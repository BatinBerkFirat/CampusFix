"""Integration tests verifying Repository Pattern swapability, SQLite persistence, and latency (N2, N4)."""
from pathlib import Path
import time

import pytest

from thksolver.models.enums import IssueCategory, IssueStatus
from thksolver.models.exceptions import ValidationError
from thksolver.repositories.in_memory import (
    InMemoryIssueRepository,
    InMemoryUserRepository,
)
from thksolver.repositories.sqlite_repo import SQLiteIssueRepository
from thksolver.services.issue_service import IssueService
from thksolver.services.notification import InMemoryNotificationService


@pytest.mark.parametrize("backend", ["in_memory", "sqlite"])
def test_full_issue_lifecycle_behaves_identically_across_repository_backends(
    backend: str,
    tmp_path: Path,
    user_repo: InMemoryUserRepository,
) -> None:
    if backend == "in_memory":
        repo = InMemoryIssueRepository()
    else:
        repo = SQLiteIssueRepository(str(tmp_path / "thksolver.db"))

    notifier = InMemoryNotificationService()
    service = IssueService(
        issue_repository=repo,
        user_repository=user_repo,
        notification_service=notifier,
    )

    created = service.create_issue(
        reporter_id="USR-STU-01",
        location="Engineering Building - Room B302",
        description="Projector mounting bracket is loose.",
        category=IssueCategory.AV_EQUIPMENT,
    )
    service.assign_issue(created.issue_id, "USR-FAC-01", "USR-TECH-01")
    service.update_status(created.issue_id, "USR-TECH-01", IssueStatus.IN_PROGRESS)
    closed = service.update_status(
        created.issue_id,
        "USR-TECH-01",
        IssueStatus.CLOSED,
        resolution_note="Tightened ceiling bolts and aligned projector.",
    )

    assert closed.status == IssueStatus.CLOSED
    stats = service.get_department_statistics("USR-ADM-01", "Computer Engineering")
    assert stats.total_issues == 1
    assert stats.counts_by_status["CLOSED"] == 1

    if isinstance(repo, SQLiteIssueRepository):
        repo.close()


def test_sqlite_repository_persists_data_across_reconnections_and_avoids_partial_saves(
    tmp_path: Path,
    user_repo: InMemoryUserRepository,
) -> None:
    db_file = str(tmp_path / "persisted.db")
    repo_1 = SQLiteIssueRepository(db_file)
    service_1 = IssueService(repo_1, user_repo)

    saved = service_1.create_issue(
        reporter_id="USR-STU-01",
        location="Library - 1st Floor Entrance",
        description="Automatic sliding door sensor fails to open.",
        category=IssueCategory.SAFETY_HAZARD,
    )
    with pytest.raises(ValidationError):
        service_1.create_issue(
            reporter_id="USR-STU-01",
            location="",
            description="Invalid empty location.",
        )
    repo_1.close()

    repo_2 = SQLiteIssueRepository(db_file)
    reloaded = repo_2.get_by_id(saved.issue_id)
    assert reloaded is not None
    assert reloaded.location == "Library - 1st Floor Entrance"
    assert repo_2.count() == 1
    repo_2.close()


def test_issue_submission_completes_within_two_seconds_under_sqlite_test_conditions(
    tmp_path: Path,
    user_repo: InMemoryUserRepository,
) -> None:
    repo = SQLiteIssueRepository(str(tmp_path / "perf.db"))
    service = IssueService(repo, user_repo)

    start = time.perf_counter()
    service.create_issue(
        reporter_id="USR-STU-01",
        location="Science Hall - Room S108",
        description="Laboratory fume hood airflow alarm sounds continuously.",
        category=IssueCategory.SAFETY_HAZARD,
    )
    elapsed_seconds = time.perf_counter() - start
    repo.close()

    assert elapsed_seconds < 2.0
