"""Domain models and value objects for ThkSolver."""
from .enums import IssueCategory, IssuePriority, IssueStatus, UserRole
from .exceptions import (
    AuthorizationError,
    ThkSolverError,
    EntityNotFoundError,
    InvalidAssigneeError,
    InvalidStateTransitionError,
    ValidationError,
)
from .issue import DepartmentStatistics, Issue, PhotoAttachment, StatusHistoryEntry
from .user import Administrator, FacilitiesStaff, StudentStaff, Technician, User

__all__ = [
    "IssueCategory",
    "IssuePriority",
    "IssueStatus",
    "UserRole",
    "ThkSolverError",
    "ValidationError",
    "AuthorizationError",
    "InvalidStateTransitionError",
    "EntityNotFoundError",
    "InvalidAssigneeError",
    "PhotoAttachment",
    "StatusHistoryEntry",
    "Issue",
    "DepartmentStatistics",
    "User",
    "StudentStaff",
    "FacilitiesStaff",
    "Technician",
    "Administrator",
]
