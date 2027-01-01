"""Input validation rules for ThkSolver issues (Single Responsibility Principle)."""
from typing import Optional

from thksolver.models.exceptions import ValidationError
from thksolver.models.issue import PhotoAttachment


class IssueValidator:
    """Validates issue creation fields, optional photo attachments, and resolution notes."""

    ALLOWED_PHOTO_TYPES = frozenset({"image/jpeg", "image/png", "image/webp"})
    MAX_PHOTO_BYTES = 5 * 1024 * 1024  # 5 MB
    MIN_DESCRIPTION_LENGTH = 10
    MAX_DESCRIPTION_LENGTH = 2000
    MAX_LOCATION_LENGTH = 200

    @classmethod
    def validate_location(cls, location: str) -> str:
        cleaned = location.strip() if isinstance(location, str) else ""
        if not cleaned:
            raise ValidationError("Location must not be empty.")
        if len(cleaned) > cls.MAX_LOCATION_LENGTH:
            raise ValidationError(
                f"Location must not exceed {cls.MAX_LOCATION_LENGTH} characters."
            )
        return cleaned

    @classmethod
    def validate_description(cls, description: str) -> str:
        cleaned = description.strip() if isinstance(description, str) else ""
        if len(cleaned) < cls.MIN_DESCRIPTION_LENGTH:
            raise ValidationError(
                f"Description must be at least {cls.MIN_DESCRIPTION_LENGTH} characters."
            )
        if len(cleaned) > cls.MAX_DESCRIPTION_LENGTH:
            raise ValidationError(
                f"Description must not exceed {cls.MAX_DESCRIPTION_LENGTH} characters."
            )
        return cleaned

    @classmethod
    def validate_photo(cls, photo: Optional[PhotoAttachment]) -> Optional[PhotoAttachment]:
        if photo is None:
            return None
        if photo.content_type not in cls.ALLOWED_PHOTO_TYPES:
            raise ValidationError("Photo must be JPEG, PNG, or WebP.")
        if photo.size_bytes <= 0 or photo.size_bytes > cls.MAX_PHOTO_BYTES:
            raise ValidationError("Photo size must be between 1 byte and 5 MB.")
        if photo.exif_stripped is not True:
            raise ValidationError("Photo EXIF metadata must be stripped before storage.")
        return photo

    @classmethod
    def validate_resolution_note(cls, note: Optional[str]) -> str:
        cleaned = note.strip() if isinstance(note, str) else ""
        if len(cleaned) < 5:
            raise ValidationError(
                "Closing an issue requires a resolution note of at least 5 characters."
            )
        return cleaned
