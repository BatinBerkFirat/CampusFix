"""Abstract Repository interfaces (Data Access Layer boundary).

These interfaces isolate the Business Logic Layer from concrete storage engines
(In-Memory, SQLite, PostgreSQL), allowing storage implementations to change
without modifying IssueService.
"""
from abc import ABC, abstractmethod
from typing import List, Optional

from campusfix.models.issue import Issue
from campusfix.models.user import User


class IssueRepository(ABC):
    """Abstract contract for persisting and querying facility issues."""

    @abstractmethod
    def save(self, issue: Issue) -> Issue:
        """Persist a new or updated issue atomically."""

    @abstractmethod
    def get_by_id(self, issue_id: str) -> Optional[Issue]:
        """Return the issue with the given ID, or None if not found."""

    @abstractmethod
    def list_by_reporter(self, reporter_id: str) -> List[Issue]:
        """Return all issues submitted by a specific reporter."""

    @abstractmethod
    def list_by_technician(self, technician_id: str) -> List[Issue]:
        """Return all issues currently assigned to a specific technician."""

    @abstractmethod
    def list_all(self, department: Optional[str] = None) -> List[Issue]:
        """Return all issues, optionally filtered by department."""

    @abstractmethod
    def count(self) -> int:
        """Return total number of stored issues."""


class UserRepository(ABC):
    """Abstract contract for retrieving CampusFix user accounts."""

    @abstractmethod
    def save(self, user: User) -> User:
        """Persist a user record."""

    @abstractmethod
    def get_by_id(self, user_id: str) -> Optional[User]:
        """Return a user by ID, or None if not found."""
