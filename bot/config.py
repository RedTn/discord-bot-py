import os

from dotenv import load_dotenv

load_dotenv()


def get_discord_token() -> str:
    token = os.getenv("DISCORD_BOT_TOKEN", "")
    if not token:
        raise ValueError("DISCORD_BOT_TOKEN environment variable is required")
    return token


def get_stock_api_keys() -> list[str]:
    raw = os.getenv("STOCK_API_KEYS", "")
    if not raw:
        return []
    return [k.strip() for k in raw.split(",") if k.strip()]


COMMAND_PREFIX = "!"
