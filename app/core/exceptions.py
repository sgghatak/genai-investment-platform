"""
Custom application exceptions.
"""


class InvestmentPlatformError(Exception):
    """Base exception for the application."""


class ConfigurationError(InvestmentPlatformError):
    """Raised when application configuration is invalid."""


class DatabaseError(InvestmentPlatformError):
    """Raised for database-related errors."""


class PortfolioImportError(InvestmentPlatformError):
    """Raised when portfolio import fails."""


class ValidationError(InvestmentPlatformError):
    """Raised when data validation fails."""