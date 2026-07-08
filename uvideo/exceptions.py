"""Custom exceptions for uVideo."""


class UVideoError(Exception):
    """Base exception for uVideo errors."""


class ConfigError(UVideoError):
    """Raised when project configuration is invalid."""


class AssetNotFoundError(UVideoError):
    """Raised when a required input asset is missing."""


class RenderError(UVideoError):
    """Raised when rendering fails."""
