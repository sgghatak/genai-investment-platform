from loguru import logger

from app.config import configure_logging, settings


def main():
    configure_logging()

    logger.info(f"Starting {settings.app_name}")
    logger.info(f"Environment: {settings.app_env}")
    logger.info("Application initialized successfully")


if __name__ == "__main__":
    main()