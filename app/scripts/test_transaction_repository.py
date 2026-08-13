"""
Integration test for TransactionRepository.

Tests Transaction creation, retrieval, and listing
against the configured PostgreSQL database.
"""

from datetime import date
from decimal import Decimal

from loguru import logger

from app.core.enums import AssetType, Currency, Provider, SourceType, TransactionType
from app.database.models.investment import Investment
from app.database.models.portfolio_source import PortfolioSource
from app.database.models.transaction import Transaction
from app.database.session import SessionLocal
from app.repositories.transaction_repository import TransactionRepository


def main() -> None:
    logger.info("Starting TransactionRepository integration test...")

    with SessionLocal() as session:
        repository = TransactionRepository(session)

        # ---------------------------------------------------------
        # Create test PortfolioSource
        # ---------------------------------------------------------
        logger.info("Creating test portfolio source...")

        source = PortfolioSource(
            name="Transaction Repository Test Source",
            provider=Provider.GOOGLE,
            source_type=SourceType.GOOGLE_SHEET,
            config={},
        )

        session.add(source)
        session.flush()

        logger.success(f"Created source: {source.id}")

        # ---------------------------------------------------------
        # Create test Investment
        # ---------------------------------------------------------
        logger.info("Creating test investment...")

        investment = Investment(
            portfolio_source_id=source.id,
            amfi_code="149816",
            scheme_name="DSP Global Innovation Overseas Equity FoF",
            sheet_name="DSP Global Innovation Overseas Equity FoF",
            asset_type=AssetType.MUTUAL_FUND,
            currency=Currency.INR,
        )

        session.add(investment)
        session.flush()

        logger.success(f"Created investment: {investment.id}")

        # ---------------------------------------------------------
        # Create Transaction
        # ---------------------------------------------------------
        logger.info("Creating transaction...")

        transaction = Transaction(
            investment_id=investment.id,
            transaction_date=date(2022, 5, 23),
            transaction_type=TransactionType.PURCHASE,
            amount=Decimal("999.95"),
            units=Decimal("116.424"),
            price=Decimal("8.5889"),
        )

        created = repository.create(transaction)

        logger.success(f"Created transaction: {created.id}")

        # ---------------------------------------------------------
        # Verify get_by_id()
        # ---------------------------------------------------------
        logger.info("Fetching transaction by ID...")

        fetched = repository.get_by_id(created.id)

        assert fetched is not None
        assert fetched.id == created.id
        assert fetched.investment_id == investment.id
        assert fetched.transaction_date == date(2022, 5, 23)
        assert fetched.transaction_type == TransactionType.PURCHASE
        assert fetched.amount == Decimal("999.95")
        assert fetched.units == Decimal("116.424")
        assert fetched.price == Decimal("8.5889")

        logger.success("Transaction retrieval verified.")

        # ---------------------------------------------------------
        # Verify list_by_investment()
        # ---------------------------------------------------------
        logger.info("Listing transactions for investment...")

        transactions = repository.list_by_investment(
            investment.id
        )

        assert len(transactions) == 1
        assert transactions[0].id == created.id

        logger.success(
            f"Found {len(transactions)} transaction(s) "
            "for investment."
        )

        # ---------------------------------------------------------
        # Rollback test data
        # ---------------------------------------------------------
        session.rollback()

    logger.success(
        "TransactionRepository integration test passed."
    )


if __name__ == "__main__":
    main()