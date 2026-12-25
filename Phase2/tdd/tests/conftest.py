"""Shared pytest fixtures for CampusFix TDD suite (synthetic role accounts only)."""
import pytest

from campusfix.models.user import (
    Administrator,
    FacilitiesStaff,
    StudentStaff,
    Technician,
)
from campusfix.repositories.in_memory import (
    InMemoryIssueRepository,
    InMemoryUserRepository,
)
from campusfix.services.issue_service import IssueService
from campusfix.services.notification import InMemoryNotificationService


@pytest.fixture
def issue_repo() -> InMemoryIssueRepository:
    return InMemoryIssueRepository()


@pytest.fixture
def user_repo() -> InMemoryUserRepository:
    repo = InMemoryUserRepository()
    repo.save(
        StudentStaff(
            user_id="USR-STU-01",
            full_name="Student Reporter A",
            email="student.a@campus.edu.tr",
            department="Computer Engineering",
        )
    )
    repo.save(
        StudentStaff(
            user_id="USR-STU-02",
            full_name="Student Reporter B",
            email="student.b@campus.edu.tr",
            department="Electrical Engineering",
        )
    )
    repo.save(
        FacilitiesStaff(
            user_id="USR-FAC-01",
            full_name="Facilities Coordinator",
            email="facilities@campus.edu.tr",
            department="Facilities Office",
        )
    )
    repo.save(
        Technician(
            user_id="USR-TECH-01",
            full_name="HVAC Technician",
            email="tech.hvac@campus.edu.tr",
            department="Facilities Office",
            specialty="HVAC",
        )
    )
    repo.save(
        Technician(
            user_id="USR-TECH-02",
            full_name="Electrical Technician",
            email="tech.elec@campus.edu.tr",
            department="Facilities Office",
            specialty="Electrical",
        )
    )
    repo.save(
        Technician(
            user_id="USR-TECH-INACTIVE",
            full_name="Former Technician",
            email="tech.inactive@campus.edu.tr",
            department="Facilities Office",
            specialty="Plumbing",
            is_active=False,
        )
    )
    repo.save(
        Administrator(
            user_id="USR-ADM-01",
            full_name="Department Administrator",
            email="admin.ceng@campus.edu.tr",
            department="Computer Engineering",
        )
    )
    return repo


@pytest.fixture
def notifier() -> InMemoryNotificationService:
    return InMemoryNotificationService()


@pytest.fixture
def issue_service(
    issue_repo: InMemoryIssueRepository,
    user_repo: InMemoryUserRepository,
    notifier: InMemoryNotificationService,
) -> IssueService:
    return IssueService(
        issue_repository=issue_repo,
        user_repository=user_repo,
        notification_service=notifier,
    )
