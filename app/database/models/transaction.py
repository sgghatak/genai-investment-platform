"""
Transaction ORM model.

Represents an immutable financial event associated with an Investment.

Examples:
    - Purchase
    - Redemption
    - Dividend

Transaction records are the source of truth for investment activity.
"""

from __future__ import annotations

from datetime import date
from decimal import Decimal
from typing import TYPE_CHECKING
from uuid import UUID

from sqlalchemy import Date, Enum, ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.constants import (
    TRANSACTION_AMOUNT_PRECISION,
    TRANSACTION_AMOUNT_SCALE,
    TRANSACTION_PRICE_PRECISION,
    TRANSACTION_PRICE_SCALE,
    TRANSACTION_UNITS_PRECISION,
    TRANSACTION_UNITS_SCALE,
)
from app.core.enums import TransactionType
from app.database import BaseModel

if TYPE_CHECKING:
    from app.database.models.investment import Investment


class Transaction(BaseModel):
    """
    Represents an immutable financial event.

    Examples:
        - Purchase
        - Redemption
        - Dividend
    """

    __tablename__ = "transactions"

    investment_id: Mapped[UUID] = mapped_column(
        ForeignKey(
            "investments.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )

    transaction_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    transaction_type: Mapped[TransactionType] = mapped_column(
        Enum(TransactionType, name="transaction_type"),
        nullable=False,
    )

    amount: Mapped[Decimal] = mapped_column(
        Numeric(
            precision=TRANSACTION_AMOUNT_PRECISION,
            scale=TRANSACTION_AMOUNT_SCALE,
        ),
        nullable=False,
    )

    units: Mapped[Decimal | None] = mapped_column(
        Numeric(
            precision=TRANSACTION_UNITS_PRECISION,
            scale=TRANSACTION_UNITS_SCALE,
        ),
        nullable=True,
    )

    price: Mapped[Decimal | None] = mapped_column(
        Numeric(
            precision=TRANSACTION_PRICE_PRECISION,
            scale=TRANSACTION_PRICE_SCALE,
        ),
        nullable=True,
    )

    investment: Mapped["Investment"] = relationship(
        back_populates="transactions",
        lazy="select",
    )