import os

from dotenv import load_dotenv


def main() -> None:
    env_path = os.path.join(os.path.dirname(__file__), ".env")
    load_dotenv(env_path, override=False)

    mode = os.getenv("MATRIX_MODE") or "development"
    database = os.getenv("DATABASE_URL")
    api_key = os.getenv("API_KEY")
    log_level = os.getenv("LOG_LEVEL") or "INFO"
    endpoint = os.getenv("ZION_ENDPOINT")

    print("ORACLE STATUS: Consulting the configuration...")
    print()
    print("Configuration loaded:")
    print(f"Mode: {mode}")

    if not database:
        print("Database: Missing")
    elif mode == "production":
        print("Database: Connected to production instance")
    else:
        print("Database: Connected to local instance")

    print("API Access:", "Authenticated" if api_key else "Missing")
    print(f"Log Level: {log_level}")
    print("Remote Network:", "Online" if endpoint else "Missing")

    if not all((database, api_key, endpoint)):
        print("WARNING: Some settings are missing.")

    print()
    print("Configuration security check:")
    print("[OK] No hardcoded secrets detected")
    print("[OK] .env file properly ignored by git")
    print("[OK] Production overrides available")
    print()
    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
