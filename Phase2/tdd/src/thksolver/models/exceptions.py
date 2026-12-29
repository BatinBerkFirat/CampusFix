"""Domain-specific exception hierarchy for ThkSolver."""


class ThkSolverError(Exception):
    """Base exception for all ThkSolver business-rule violations."""


class ValidationError(ThkSolverError):
    """Raised when input data fails validation rules."""


class AuthorizationError(ThkSolverError):
    """Raised when a user attempts an action outside their role or ownership."""


class InvalidStateTransitionError(ThkSolverError):
    """Raised when an issue status change violates the allowed lifecycle."""


class EntityNotFoundError(ThkSolverError):
    """Raised when an issue or user record cannot be found."""


class InvalidAssigneeError(ThkSolverError):
    """Raised when assignment targets a non-technician or inactive user."""
