class SIRLError(Exception):
    """Base class for all SIRL compiler errors."""
    pass


class LexicalError(SIRLError):
    """Raised when an invalid token is found."""
    pass


class SyntaxError(SIRLError):
    """Raised when source code violates grammar rules."""
    pass


class SemanticError(SIRLError):
    """Raised when source code violates semantic rules."""
    pass
