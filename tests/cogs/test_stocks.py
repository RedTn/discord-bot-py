from unittest.mock import AsyncMock, MagicMock

import pytest

from bot.cogs.stocks import StocksCog


@pytest.fixture
def stock_client():
    return MagicMock()


@pytest.fixture
def bot(stock_client):
    b = MagicMock()
    b.muted_state = MagicMock()
    b.muted_state.is_muted.return_value = False
    b.stock_client = stock_client
    return b


@pytest.fixture
def ctx():
    c = MagicMock()
    c.guild = MagicMock()
    c.guild.id = 123
    c.send = AsyncMock()
    return c


class TestQuoteCommand:
    @pytest.mark.asyncio
    async def test_no_stock_client(self, bot, ctx):
        bot.stock_client = None
        cog = StocksCog(bot)
        await cog.quote.callback(cog, ctx, symbol="AAPL")
        ctx.send.assert_awaited_once()
        assert "not configured" in ctx.send.call_args.args[0].lower()

    @pytest.mark.asyncio
    async def test_successful_quote(self, bot, ctx, stock_client):
        stock_client.fetch_quote = AsyncMock(
            return_value={
                "Global Quote": {
                    "01. symbol": "AAPL",
                    "05. price": "150.00",
                    "09. change": "+1.50",
                }
            }
        )
        stock_client.fetch_overview = AsyncMock(return_value={"Name": "Apple Inc"})
        stock_client.fetch_daily = AsyncMock(
            return_value={
                "2024-01-02": {"1. open": "149"},
                "2024-01-01": {"1. open": "148"},
            }
        )
        cog = StocksCog(bot)
        await cog.quote.callback(cog, ctx, symbol="AAPL")
        assert ctx.send.await_count >= 1

    @pytest.mark.asyncio
    async def test_quote_api_failure(self, bot, ctx, stock_client):
        stock_client.fetch_quote = AsyncMock(return_value=None)
        stock_client.fetch_overview = AsyncMock(return_value=None)
        stock_client.fetch_daily = AsyncMock(return_value=None)
        cog = StocksCog(bot)
        await cog.quote.callback(cog, ctx, symbol="AAPL")
        ctx.send.assert_awaited()
        assert "error" in ctx.send.call_args.args[0].lower()

    @pytest.mark.asyncio
    async def test_intraday_timeline(self, bot, ctx, stock_client):
        stock_client.fetch_quote = AsyncMock(
            return_value={
                "Global Quote": {
                    "01. symbol": "AAPL",
                    "05. price": "150.00",
                    "09. change": "+1.50",
                }
            }
        )
        stock_client.fetch_overview = AsyncMock(return_value={"Name": "Apple Inc"})
        stock_client.fetch_intraday = AsyncMock(
            return_value={
                "2024-01-01 10:00:00": {"1. open": "150"},
            }
        )
        cog = StocksCog(bot)
        await cog.quote.callback(cog, ctx, symbol="AAPL", timeline="intraday")
        assert ctx.send.await_count >= 1
