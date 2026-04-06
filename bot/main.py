import logging

import discord
from discord.ext import commands

from bot.config import COMMAND_PREFIX, get_discord_token, get_stock_api_keys
from bot.services.stock_api import StockAPIClient
from bot.state.muted import MutedState
from bot.state.watch import WatchState

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

COG_EXTENSIONS = [
    "bot.cogs.jokes",
    "bot.cogs.stocks",
    "bot.cogs.alerts",
    "bot.cogs.moderation",
    "bot.cogs.fun",
]


class DiscordBot(commands.Bot):
    def __init__(self) -> None:
        intents = discord.Intents.default()
        intents.message_content = True
        intents.members = True
        intents.presences = True
        super().__init__(command_prefix=COMMAND_PREFIX, intents=intents)

        self.muted_state = MutedState()
        self.watch_state = WatchState()

        stock_keys = get_stock_api_keys()
        self.stock_client = StockAPIClient(stock_keys) if stock_keys else None

    async def setup_hook(self) -> None:
        for ext in COG_EXTENSIONS:
            await self.load_extension(ext)
        logger.info("All extensions loaded.")

    async def on_ready(self) -> None:
        logger.info("Bot ready as %s", self.user)


def main() -> None:
    bot = DiscordBot()
    bot.run(get_discord_token())


if __name__ == "__main__":
    main()
