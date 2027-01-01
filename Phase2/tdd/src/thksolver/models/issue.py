"""Issue domain entity, optional photo metadata, status audit history, and statistics."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Dict, List, Optional

from .enums import IssueCategory, IssuePriority, IssueStatus


@dataclass(frozen=True)
class PhotoAttachment:
    filename: str
    content_type: str
    size_bytes: int
    storage_key: str
    exif_stripped: bool = False


@dataclass(frozen=True)
class StatusHistoryEntry:
    from_status: Optional[IssueStatus]
    to_status: IssueStatus
    changed_by_id: str
    timestamp: datetime
    note: str = ""


@dataclass
class Issue:
    issue_id: str
    reporter_id: str
    department: str
    location: str
    description: str
    category: IssueCategory = IssueCategory.OTHER
    priority: IssuePriority = IssuePriority.NORMAL
    status: IssueStatus = IssueStatus.OPEN
    photo: Optional[PhotoAttachment] = None
    assigned_technician_id: Optional[str] = None
    resolution_note: Optional[str] = None
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    closed_at: Optional[datetime] = None
    history: List[StatusHistoryEntry] = field(default_factory=list)


@dataclass(frozen=True)
class DepartmentStatistics:
    department: Optional[str]
    total_issues: int
    counts_by_status: Dict[str, int]
    average_resolution_hours: Optional[float]
