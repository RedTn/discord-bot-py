import urllib.parse
import json

import discord
from discord.ext import commands


QUICKCHART_BASE = "https://quickchart.io/chart"


def build_chart_url(symbol: str, time_series: dict) -> str:
    data_points = [
        {"x": date, "y": float(values["1. open"])}
        for date, values in sorted(time_series.items())
    ]
    config = {
        "type": "line",
        "data": {
            "datasets": [
                {
                    "label": symbol,
                    "data": data_points,
                    "backgroundColor": "#7289d9",
                }
            ]
        },
        "options": {
            "scales": {
                "xAxes": [{"type": "time", "distribution": "series"}],
                "yAxes": [{}],
            }
        },
    }
    encoded = urllib.parse.quote(json.dumps(config))
    return f"{QUICKCHART_BASE}?c={encoded}&w=1500&h=800"


class StocksCog(commands.Cog):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @commands.command(
        name="quote", help="Fetch stock quote: !quote <symbol> [intraday]"
    )
    async def quote(
        self,
        ctx: commands.Context,
        symbol: str = "",
        timeline: str = "",
    ) -> None:
        if not self.bot.stock_client:
            await ctx.send("Stock API not configured.")
            return

        if not symbol:
            await ctx.send("Usage: !quote <symbol> [intraday]")
            return

        symbol = symbol.upper()
        client = self.bot.stock_client

        quote_data = await client.fetch_quote(symbol)
        overview_data = await client.fetch_overview(symbol)

        if quote_data and "Global Quote" in quote_data:
            gq = quote_data["Global Quote"]
            name = overview_data.get("Name", symbol) if overview_data else symbol
            price = gq.get("05. price", "N/A")
            change = gq.get("09. change", "N/A")
            await ctx.send(f"{name}, Price: {price}, Change: {change}")
        else:
            await ctx.send("An error has occurred.")
            return

        if timeline == "intraday":
            series_data = await client.fetch_intraday(symbol)
        else:
            series_data = await client.fetch_daily(symbol)

        if series_data:
            chart_url = build_chart_url(symbol, series_data)
            embed = discord.Embed(title=symbol)
            embed.set_image(url=chart_url)
            await ctx.send(embed=embed)
        else:
            await ctx.send("An error has occurred.")


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(StocksCog(bot))
