class SpendWiseError(Exception):
    """Base exception for spend-wise."""


class InvalidDateError(SpendWiseError):
    """Raised when a date is invalid."""