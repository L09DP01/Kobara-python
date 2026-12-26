class KobaraError(Exception):
    """Base exception for all Kobara errors."""
    pass

class KobaraAPIError(KobaraError):
    """Exception raised when an API request returns an error response."""
    def __init__(self, message, status_code=None, error_type=None, code=None, payment_id=None):
        super().__init__(message)
        self.status_code = status_code
        self.error_type = error_type
        self.code = code
        self.payment_id = payment_id

class KobaraSignatureVerificationError(KobaraError):
    """Exception raised when webhook signature verification fails."""
    pass
