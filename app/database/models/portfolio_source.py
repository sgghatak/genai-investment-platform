"""
PortfolioSource ORM model.

Represents an external source of investment data.

Examples:
    - Google Sheets
    - CSV
    - Broker API

A PortfolioSource owns one or more Investment records.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import Boolean, Enum, String
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.constants import PORTFOLIO_SOURCE_NAME_LENGTH
from app.core.enums import Provider, SourceType
from app.database import BaseModel

if TYPE_CHECKING:
    from app.database.models.investment import Investment


class PortfolioSource(BaseModel):
    """
    Represents an external source of investment data.

    Examples:
        - Google Sheets
        - CSV
        - Broker API

    A PortfolioSource owns one or more Investment records.
    """

    __tablename__ = "portfolio_sources"

    name: Mapped[str] = mapped_column(
        String(PORTFOLIO_SOURCE_NAME_LENGTH),
        nullable=False,
    )

    provider: Mapped[Provider] = mapped_column(
        Enum(Provider, name="provider"),
        nullable=False,
    )

    source_type: Mapped[SourceType] = mapped_column(
        Enum(SourceType, name="source_type"),
        nullable=False,
    )

    config: Mapped[dict] = mapped_column(
        JSONB,
        nullable=False,
        default=dict,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
    )

    investments: Mapped[list["Investment"]] = relationship(
        back_populates="portfolio_source",
        cascade="all, delete-orphan",
        lazy="select",
    )