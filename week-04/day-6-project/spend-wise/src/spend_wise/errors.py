class SpendWiseError(Exception):
    """Base error for SpendWise."""


class InvalidAmountError(SpendWiseError):
    """Raised when an amount is invalid."""


class InvalidDateError(SpendWiseError):
    """Raised when a date is invalid."""


class StorageError(SpendWiseError):
    """Raised when storage operations fail."""


class UnknownCategoryError(SpendWiseError):
    """Raised when a category is unknown."""
