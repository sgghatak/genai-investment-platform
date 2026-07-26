from enum import Enum


class AssetType(str, Enum):
    """Supported investment asset types."""

    MUTUAL_FUND = "Mutual Fund"
    ETF = "ETF"
    STOCK = "Stock"
    REIT = "REIT"
    INVIT = "InvIT"
    COMMODITY = "Commodity"
    BOND = "Bond"
    CASH = "Cash"
    OTHER = "Other"


class Currency(str, Enum):
    """Supported currencies."""

    INR = "INR"
    USD = "USD"


class Environment(str, Enum):
    """Application environments."""

    DEVELOPMENT = "development"
    TEST = "test"
    PRODUCTION = "production"