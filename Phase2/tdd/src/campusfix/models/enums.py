"""Enumerations for user roles, issue lifecycle statuses, categories, and priority."""
from enum import Enum


class UserRole(str, Enum):
    STUDENT_STAFF = "STUDENT_STAFF"
    FACILITIES_STAFF = "FACILITIES_STAFF"
    TECHNICIAN = "TECHNICIAN"
    ADMINISTRATOR = "ADMINISTRATOR"


class IssueStatus(str, Enum):
    OPEN = "OPEN"
    ASSIGNED = "ASSIGNED"
    IN_PROGRESS = "IN_PROGRESS"
    CLOSED = "CLOSED"


class IssueCategory(str, Enum):
    HVAC = "HVAC"
    ELECTRICAL = "ELECTRICAL"
    PLUMBING = "PLUMBING"
    AV_EQUIPMENT = "AV_EQUIPMENT"
    STRUCTURAL = "STRUCTURAL"
    SAFETY_HAZARD = "SAFETY_HAZARD"
    OTHER = "OTHER"


class IssuePriority(str, Enum):
    LOW = "LOW"
    NORMAL = "NORMAL"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"
