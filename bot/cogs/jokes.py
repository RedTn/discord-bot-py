from discord.ext import commands

from bot.services.joke_api import fetch_dark_joke, fetch_random_joke


class JokesCog(commands.Cog):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @commands.command(name="joke", help="Random joke")
    async def joke(self, ctx: commands.Context) -> None:
        result = await fetch_random_joke()
        if result is None:
            await ctx.send("Couldn't fetch a joke right now.")
            return
        setup, punchline = result
        await ctx.send(setup)
        await ctx.send(f"||{punchline}||")

    @commands.command(name="njoke", help="Random dark joke")
    async def njoke(self, ctx: commands.Context) -> None:
        result = await fetch_dark_joke()
        if result is None:
            await ctx.send("Couldn't fetch a joke right now.")
            return
        setup, delivery = result
        await ctx.send(setup)
        await ctx.send(f"||{delivery}||")


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(JokesCog(bot))
