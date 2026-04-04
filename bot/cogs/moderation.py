from discord.ext import commands


class ModerationCog(commands.Cog):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @commands.command(name="mute", help="Mute bot in this guild")
    async def mute(self, ctx: commands.Context) -> None:
        if ctx.guild is None:
            return
        self.bot.muted_state.add(str(ctx.guild.id))
        await ctx.send("Alright, I'm muted.")

    @commands.command(name="unmute", help="Unmute bot in this guild")
    async def unmute(self, ctx: commands.Context) -> None:
        if ctx.guild is None:
            return
        self.bot.muted_state.remove(str(ctx.guild.id))
        await ctx.send("Woohoo, I'm unmuted.")


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(ModerationCog(bot))
