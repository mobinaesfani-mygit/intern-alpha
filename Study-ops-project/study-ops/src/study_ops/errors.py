class StudyOpsError(Exception):
    """Root of every StudyOps error."""


class InvalidCardError(StudyOpsError, ValueError):
    """Raised when a card breaks the card contract."""
