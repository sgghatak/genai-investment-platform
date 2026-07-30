from enum import StrEnum


class Environment(StrEnum):
    DEVELOPMENT = "development"
    TEST = "test"
    PRODUCTION = "production"


class Currency(StrEnum):
    INR = "INR"
    USD = "USD"


class AssetType(StrEnum):
    MUTUAL_FUND = "mutual_fund"
    ETF = "etf"
    STOCK = "stock"
    BOND = "bond"
    REIT = "reit"
    INVIT = "invit"
    GOLD = "gold"
    CASH = "cash"
    OTHER = "other"


class SourceType(StrEnum):
    GOOGLE_SHEET = "google_sheet"
    CSV = "csv"
    API = "api"


class Provider(StrEnum):
    GOOGLE = "google"
    CAMS = "cams"
    KFINTECH = "kfintech"
    ZERODHA = "zerodha"
    GROWW = "groww"
    MANUAL = "manual"