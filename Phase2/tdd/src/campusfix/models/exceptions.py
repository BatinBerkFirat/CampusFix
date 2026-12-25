"""Domain-specific exception hierarchy for CampusFix."""


class CampusFixError(Exception):
    """Base exception for all CampusFix business-rule violations."""


class ValidationError(CampusFixError):
    """Raised when input data fails validation rules."""


class AuthorizationError(CampusFixError):
    """Raised when a user attempts an action outside their role or ownership."""


class InvalidStateTransitionError(CampusFixError):
    """Raised when an issue status change violates the allowed lifecycle."""


class EntityNotFoundError(CampusFixError):
    """Raised when an issue or user record cannot be found."""


class InvalidAssigneeError(CampusFixError):
    """Raised when assignment targets a non-technician or inactive user."""
