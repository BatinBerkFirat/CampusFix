"""User domain hierarchy supporting Role-Based Access Control (RBAC)."""
from dataclasses import dataclass

from .enums import UserRole


@dataclass
class User:
    user_id: str
    full_name: str
    email: str
    department: str
    role: UserRole
    is_active: bool = True

    def can_report_issue(self) -> bool:
        return self.is_active and self.role == UserRole.STUDENT_STAFF

    def can_assign_issue(self) -> bool:
        return self.is_active and self.role == UserRole.FACILITIES_STAFF

    def can_update_assigned_issue(self) -> bool:
        return self.is_active and self.role == UserRole.TECHNICIAN

    def can_view_statistics(self) -> bool:
        return self.is_active and self.role == UserRole.ADMINISTRATOR


@dataclass
class StudentStaff(User):
    role: UserRole = UserRole.STUDENT_STAFF


@dataclass
class FacilitiesStaff(User):
    role: UserRole = UserRole.FACILITIES_STAFF


@dataclass
class Technician(User):
    specialty: str = "General Maintenance"
    role: UserRole = UserRole.TECHNICIAN


@dataclass
class Administrator(User):
    role: UserRole = UserRole.ADMINISTRATOR
