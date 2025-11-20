class DataValidationError(Exception):
    """Raised when input data is invalid or inconsistent."""
    pass


class DatabaseError(Exception):
    """Raised when a database operation fails."""
    pass
