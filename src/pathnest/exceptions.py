class PathNestError(Exception):
    """Base exception for pathnest."""


class PathNotFoundError(PathNestError, KeyError):
    """Raised when a path does not exist."""
