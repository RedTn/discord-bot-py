import re
import logging

import discord
from discord.ext import commands, tasks

from bot.utils.mentions import mention_users
from bot.utils.messaging import send_to_channel

logger = logging.getLogger(__name__)

MENTION_RE = re.compile(r"<@!?(\d+)>")


def parse_mention(text: str) -> str | None:
    m = MENTION_RE.fullmatch(text)
    return m.group(1) if m else None


class AlertsCog(commands.Cog):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot
        self.check_watches.start()

    def cog_unload(self) -> None:
        self.check_watches.cancel()

    @commands.command(
        name="alert", help="Alert when all mentioned players are online for a game"
    )
    async def alert(self, ctx: commands.Context, *, game: str = "") -> None:
        if not ctx.guild or not ctx.channel:
            return

        player_ids = [str(u.id) for u in ctx.message.mentions]
        clean_game = MENTION_RE.sub("", game).strip()

        if not clean_game or not player_ids:
            await ctx.send("Usage: !alert <game> @user1 @user2 ...")
            return

        self.bot.watch_state.add(
            player_ids=player_ids,
            game=clean_game,
            guild_id=str(ctx.guild.id),
            channel_id=str(ctx.channel.id),
        )
        await ctx.send(f"Alerting for game {clean_game}.")

    @commands.command(name="removealerts", help="Remove all game alerts")
    async def removealerts(self, ctx: commands.Context) -> None:
        self.bot.watch_state.remove_all()
        await ctx.send("Removing all alerts.")

    @tasks.loop(seconds=1.5)
    async def check_watches(self) -> None:
        for watch in self.bot.watch_state.get_all():
            guild = self.bot.get_guild(int(watch["guild_id"]))
            if not guild:
                continue
            channel = guild.get_channel(int(watch["channel_id"]))
            if not channel or not isinstance(channel, discord.TextChannel):
                continue

            online_ids = {
                str(m.id)
                for m in guild.members
                if m.status != discord.Status.offline
            }

            if all(pid in online_ids for pid in watch["player_ids"]):
                players_str = mention_users(watch["player_ids"])
                await send_to_channel(
                    f"{watch['game']} group is online. {players_str} game?",
                    channel,
                    watch["guild_id"],
                    self.bot.muted_state,
                )
                self.bot.watch_state.remove(watch["id"])

    @check_watches.before_loop
    async def before_check_watches(self) -> None:
        await self.bot.wait_until_ready()


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(AlertsCog(bot))
