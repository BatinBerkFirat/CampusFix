"""Repository abstractions and concrete implementations."""
from .base import IssueRepository, UserRepository
from .in_memory import InMemoryIssueRepository, InMemoryUserRepository
from .sqlite_repo import SQLiteIssueRepository

__all__ = [
    "IssueRepository",
    "UserRepository",
    "InMemoryIssueRepository",
    "InMemoryUserRepository",
    "SQLiteIssueRepository",
]
