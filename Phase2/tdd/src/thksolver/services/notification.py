"""Notification service interface (second architectural point of likely change)."""
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class NotificationMessage:
    recipient_id: str
    subject: str
    body: str
    issue_id: str


class NotificationService(ABC):
    """Abstract notification channel (can swap between Email, SMS, Push, or In-Memory)."""

    @abstractmethod
    def notify(self, recipient_id: str, subject: str, body: str, issue_id: str) -> None:
        """Send a status or assignment notification to a user."""


class InMemoryNotificationService(NotificationService):
    """Captures notifications in memory for unit and integration tests."""

    def __init__(self) -> None:
        self.sent_messages: List[NotificationMessage] = []

    def notify(self, recipient_id: str, subject: str, body: str, issue_id: str) -> None:
        self.sent_messages.append(
            NotificationMessage(
                recipient_id=recipient_id,
                subject=subject,
                body=body,
                issue_id=issue_id,
            )
        )
