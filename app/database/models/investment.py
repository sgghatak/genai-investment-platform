"""
Investment ORM model.

Represents a financial instrument such as a mutual fund,
ETF, stock, or bond.

Investment stores relatively static metadata.

Financial activity is recorded in Transaction records.
"""

from __future__ import annotations

from typing import TYPE_CHECKING
from uuid import UUID

from sqlalchemy import (
    Boolean,
    Enum,
    ForeignKey,
    String,
    UniqueConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.constants import (
    AMFI_CODE_LENGTH,
    SCHEME_NAME_LENGTH,
    SHEET_NAME_LENGTH,
)
from app.core.enums import AssetType, Currency
from app.database import BaseModel

if TYPE_CHECKING:
    from app.database.models.portfolio_source import PortfolioSource
    from app.database.models.transaction import Transaction


class Investment(BaseModel):
    """
    Represents a financial instrument.

    Examples:
        - Mutual Fund
        - ETF
        - Stock

    Investment contains relatively static metadata.
    Financial activity is recorded in Transaction records.
    """

    __tablename__ = "investments"

    __table_args__ = (
        UniqueConstraint(
            "portfolio_source_id",
            "amfi_code",
            name="uq_investment_source_amfi",
        ),
    )

    portfolio_source_id: Mapped[UUID] = mapped_column(
        ForeignKey(
            "portfolio_sources.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )

    amfi_code: Mapped[str] = mapped_column(
        String(AMFI_CODE_LENGTH),
        nullable=False,
    )

    scheme_name: Mapped[str] = mapped_column(
        String(SCHEME_NAME_LENGTH),
        nullable=False,
    )

    sheet_name: Mapped[str] = mapped_column(
        String(SHEET_NAME_LENGTH),
        nullable=False,
    )

    asset_type: Mapped[AssetType] = mapped_column(
        Enum(AssetType, name="asset_type"),
        nullable=False,
    )

    currency: Mapped[Currency] = mapped_column(
        Enum(Currency, name="currency"),
        nullable=False,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
    )

    portfolio_source: Mapped["PortfolioSource"] = relationship(
        back_populates="investments",
        lazy="select",
    )

    transactions: Mapped[list["Transaction"]] = relationship(
        back_populates="investment",
        cascade="all, delete-orphan",
        lazy="select",
    )