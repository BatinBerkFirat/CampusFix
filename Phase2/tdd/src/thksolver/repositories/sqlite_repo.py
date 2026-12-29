"""SQLite-backed IssueRepository implementation.

Demonstrates the Repository Pattern and Dependency Inversion Principle (DIP):
IssueService can switch from InMemoryIssueRepository to SQLiteIssueRepository
without modifying any business logic.
"""
from datetime import datetime
import json
import sqlite3
from typing import List, Optional

from thksolver.models.enums import IssueCategory, IssuePriority, IssueStatus
from thksolver.models.issue import Issue, PhotoAttachment, StatusHistoryEntry
from .base import IssueRepository


class SQLiteIssueRepository(IssueRepository):
    """Stores Issue aggregates atomically in a SQLite database."""

    def __init__(self, db_path: str = ":memory:") -> None:
        self._db_path = db_path
        self._conn = sqlite3.connect(db_path)
        self._conn.row_factory = sqlite3.Row
        self._create_schema()

    def _create_schema(self) -> None:
        with self._conn:
            self._conn.execute(
                """
                CREATE TABLE IF NOT EXISTS issues (
                    issue_id TEXT PRIMARY KEY,
                    reporter_id TEXT NOT NULL,
                    department TEXT NOT NULL,
                    location TEXT NOT NULL,
                    description TEXT NOT NULL,
                    category TEXT NOT NULL,
                    priority TEXT NOT NULL,
                    status TEXT NOT NULL,
                    photo_json TEXT,
                    assigned_technician_id TEXT,
                    resolution_note TEXT,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL,
                    closed_at TEXT,
                    history_json TEXT NOT NULL
                )
                """
            )

    def save(self, issue: Issue) -> Issue:
        photo_json = (
            json.dumps(
                {
                    "filename": issue.photo.filename,
                    "content_type": issue.photo.content_type,
                    "size_bytes": issue.photo.size_bytes,
                    "storage_key": issue.photo.storage_key,
                    "exif_stripped": issue.photo.exif_stripped,
                }
            )
            if issue.photo is not None
            else None
        )
        history_json = json.dumps(
            [
                {
                    "from_status": entry.from_status.value if entry.from_status else None,
                    "to_status": entry.to_status.value,
                    "changed_by_id": entry.changed_by_id,
                    "timestamp": entry.timestamp.isoformat(),
                    "note": entry.note,
                }
                for entry in issue.history
            ]
        )
        with self._conn:
            self._conn.execute(
                """
                INSERT INTO issues (
                    issue_id, reporter_id, department, location, description,
                    category, priority, status, photo_json, assigned_technician_id,
                    resolution_note, created_at, updated_at, closed_at, history_json
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(issue_id) DO UPDATE SET
                    status = excluded.status,
                    assigned_technician_id = excluded.assigned_technician_id,
                    resolution_note = excluded.resolution_note,
                    updated_at = excluded.updated_at,
                    closed_at = excluded.closed_at,
                    history_json = excluded.history_json
                """,
                (
                    issue.issue_id,
                    issue.reporter_id,
                    issue.department,
                    issue.location,
                    issue.description,
                    issue.category.value,
                    issue.priority.value,
                    issue.status.value,
                    photo_json,
                    issue.assigned_technician_id,
                    issue.resolution_note,
                    issue.created_at.isoformat(),
                    issue.updated_at.isoformat(),
                    issue.closed_at.isoformat() if issue.closed_at else None,
                    history_json,
                ),
            )
        reloaded = self.get_by_id(issue.issue_id)
        assert reloaded is not None
        return reloaded

    def get_by_id(self, issue_id: str) -> Optional[Issue]:
        row = self._conn.execute(
            "SELECT * FROM issues WHERE issue_id = ?", (issue_id,)
        ).fetchone()
        return self._row_to_issue(row) if row is not None else None

    def list_by_reporter(self, reporter_id: str) -> List[Issue]:
        rows = self._conn.execute(
            "SELECT * FROM issues WHERE reporter_id = ? ORDER BY created_at",
            (reporter_id,),
        ).fetchall()
        return [self._row_to_issue(row) for row in rows]

    def list_by_technician(self, technician_id: str) -> List[Issue]:
        rows = self._conn.execute(
            "SELECT * FROM issues WHERE assigned_technician_id = ? ORDER BY created_at",
            (technician_id,),
        ).fetchall()
        return [self._row_to_issue(row) for row in rows]

    def list_all(self, department: Optional[str] = None) -> List[Issue]:
        if department is None:
            rows = self._conn.execute(
                "SELECT * FROM issues ORDER BY created_at"
            ).fetchall()
        else:
            rows = self._conn.execute(
                "SELECT * FROM issues WHERE department = ? ORDER BY created_at",
                (department,),
            ).fetchall()
        return [self._row_to_issue(row) for row in rows]

    def count(self) -> int:
        row = self._conn.execute("SELECT COUNT(*) AS cnt FROM issues").fetchone()
        return int(row["cnt"])

    def close(self) -> None:
        self._conn.close()

    @staticmethod
    def _row_to_issue(row: sqlite3.Row) -> Issue:
        photo_data = json.loads(row["photo_json"]) if row["photo_json"] else None
        photo = PhotoAttachment(**photo_data) if photo_data else None
        history_raw = json.loads(row["history_json"])
        history = [
            StatusHistoryEntry(
                from_status=IssueStatus(item["from_status"])
                if item["from_status"]
                else None,
                to_status=IssueStatus(item["to_status"]),
                changed_by_id=item["changed_by_id"],
                timestamp=datetime.fromisoformat(item["timestamp"]),
                note=item["note"],
            )
            for item in history_raw
        ]
        return Issue(
            issue_id=row["issue_id"],
            reporter_id=row["reporter_id"],
            department=row["department"],
            location=row["location"],
            description=row["description"],
            category=IssueCategory(row["category"]),
            priority=IssuePriority(row["priority"]),
            status=IssueStatus(row["status"]),
            photo=photo,
            assigned_technician_id=row["assigned_technician_id"],
            resolution_note=row["resolution_note"],
            created_at=datetime.fromisoformat(row["created_at"]),
            updated_at=datetime.fromisoformat(row["updated_at"]),
            closed_at=datetime.fromisoformat(row["closed_at"])
            if row["closed_at"]
            else None,
            history=history,
        )
