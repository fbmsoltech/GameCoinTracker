from gamecointracker.config.settings import get_settings


def main() -> None:
    print("Hello from gamecointracker!")
    config = get_settings()
    print(f"App Name: {config.app_name}")
    print(f"Environment: {config.environment}")
