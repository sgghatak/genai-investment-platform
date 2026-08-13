"""
Repository for Transaction persistence.

Transactions are treated as immutable financial records.
The repository therefore supports creation and retrieval only.
"""

from __future__ import annotations

from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database.models.transaction import Transaction


class TransactionRepository:
    """Provides persistence operations for Transaction records."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def create(self, transaction: Transaction) -> Transaction:
        """Persist a new transaction and return it."""
        self.session.add(transaction)
        self.session.flush()
        self.session.refresh(transaction)

        return transaction

    def get_by_id(self, transaction_id: UUID) -> Transaction | None:
        """Return a transaction by ID, or None if it does not exist."""
        statement = select(Transaction).where(
            Transaction.id == transaction_id
        )

        return self.session.scalar(statement)

    def list_by_investment(
        self,
        investment_id: UUID,
    ) -> list[Transaction]:
        """Return all transactions belonging to an investment."""
        statement = (
            select(Transaction)
            .where(Transaction.investment_id == investment_id)
            .order_by(
                Transaction.transaction_date,
                Transaction.created_at,
            )
        )

        return list(self.session.scalars(statement).all())