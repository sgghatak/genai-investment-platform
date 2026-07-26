from loguru import logger
from sqlalchemy import text

from app.config import configure_logging
from app.database import engine


def main() -> None:
    configure_logging()

    logger.info("Testing PostgreSQL connection...")

    with engine.connect() as conn:
        version = conn.execute(text("SELECT version();")).scalar_one()

    logger.success("Database connection successful.")
    logger.info(version)


if __name__ == "__main__":
    main()