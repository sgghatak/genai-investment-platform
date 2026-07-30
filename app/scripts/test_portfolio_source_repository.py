from app.config import configure_logging
from app.core.enums import Provider, SourceType
from app.database.models import PortfolioSource
from app.database.session import SessionLocal
from app.repositories import PortfolioSourceRepository
from loguru import logger


def main():
    configure_logging()

    with SessionLocal() as session:
        repository = PortfolioSourceRepository(session)

        logger.info("Creating portfolio source...")

        source = PortfolioSource(
            name="Personal Portfolio",
            provider=Provider.GOOGLE,
            source_type=SourceType.GOOGLE_SHEET,
            config={
                "spreadsheet_id": "sample-sheet-id",
                "worksheet": "Portfolio",
            },
        )

        repository.create(source)

        logger.success(f"Created: {source.id}")

        fetched = repository.get_by_id(source.id)

        logger.info(f"Fetched: {fetched.name}")

        fetched.name = "Updated Portfolio"

        repository.update(fetched)

        logger.success("Updated portfolio source.")

        logger.info("Listing portfolio sources...")

        for item in repository.list_all():
            logger.info(f"{item.id} | {item.name}")

        repository.delete(fetched)

        logger.success("Deleted portfolio source.")

if __name__ == "__main__":
    main()