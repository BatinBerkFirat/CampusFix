"""In-memory repository implementations used for fast, isolated unit testing."""
from copy import deepcopy
from typing import Dict, List, Optional

from thksolver.models.issue import Issue
from thksolver.models.user import User
from .base import IssueRepository, UserRepository


class InMemoryIssueRepository(IssueRepository):
    """Stores Issue copies in a dictionary to simulate storage isolation."""

    def __init__(self) -> None:
        self._store: Dict[str, Issue] = {}

    def save(self, issue: Issue) -> Issue:
        self._store[issue.issue_id] = deepcopy(issue)
        return deepcopy(issue)

    def get_by_id(self, issue_id: str) -> Optional[Issue]:
        found = self._store.get(issue_id)
        return deepcopy(found) if found is not None else None

    def list_by_reporter(self, reporter_id: str) -> List[Issue]:
        return [
            deepcopy(issue)
            for issue in self._store.values()
            if issue.reporter_id == reporter_id
        ]

    def list_by_technician(self, technician_id: str) -> List[Issue]:
        return [
            deepcopy(issue)
            for issue in self._store.values()
            if issue.assigned_technician_id == technician_id
        ]

    def list_all(self, department: Optional[str] = None) -> List[Issue]:
        if department is None:
            return [deepcopy(issue) for issue in self._store.values()]
        return [
            deepcopy(issue)
            for issue in self._store.values()
            if issue.department == department
        ]

    def count(self) -> int:
        return len(self._store)


class InMemoryUserRepository(UserRepository):
    """Stores User records in memory."""

    def __init__(self) -> None:
        self._users: Dict[str, User] = {}

    def save(self, user: User) -> User:
        self._users[user.user_id] = deepcopy(user)
        return deepcopy(user)

    def get_by_id(self, user_id: str) -> Optional[User]:
        found = self._users.get(user_id)
        return deepcopy(found) if found is not None else None
