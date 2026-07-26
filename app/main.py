from app.config import settings


def main():
    print("=" * 50)
    print(settings.app_name)
    print("=" * 50)

    print(f"Environment : {settings.app_env}")
    print(f"Database    : {settings.db_name}")
    print(f"Log Level   : {settings.log_level}")


if __name__ == "__main__":
    main()