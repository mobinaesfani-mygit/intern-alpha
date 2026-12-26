class StudyOpsError(Exception):
    """Root of every StudyOps error."""


class InvalidCardError(StudyOpsError, ValueError):
    """Raised when a card breaks the card contract."""


class StateError(StudyOpsError):
    """The saved progress file cannot be used."""


class DeckFileError(StudyOpsError):
    """The deck file cannot be read."""
