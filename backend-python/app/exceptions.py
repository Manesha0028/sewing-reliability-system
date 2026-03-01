"""Custom exceptions."""

class MachineNotFoundError(Exception):
    """Raised when a machine is not found."""
    pass

class PredictionError(Exception):
    """Raised when a prediction fails."""
    pass

class DataValidationError(Exception):
    """Raised when data validation fails."""
    pass
