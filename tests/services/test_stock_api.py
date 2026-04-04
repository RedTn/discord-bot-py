import re
import pytest
from aioresponses import aioresponses
from bot.services.stock_api import StockAPIClient

AV_URL = re.compile(r"^https://www\.alphavantage\.co/query\?.*$")


class TestStockAPIClient:
    def test_no_keys_raises(self):
        with pytest.raises(ValueError):
            StockAPIClient([])

    @pytest.mark.asyncio
    async def test_fetch_quote_success(self):
        client = StockAPIClient(["key1"])
        with aioresponses() as m:
            m.get(
                AV_URL,
                payload={"Global Quote": {"05. price": "150.00"}},
            )
            result = await client.fetch_quote("AAPL")
            assert result["Global Quote"]["05. price"] == "150.00"

    @pytest.mark.asyncio
    async def test_fetch_quote_rotates_on_api_error(self):
        client = StockAPIClient(["bad_key", "good_key"])
        with aioresponses() as m:
            m.get(AV_URL, payload={"Information": "rate limited"})
            m.get(AV_URL, payload={"Global Quote": {"05. price": "150.00"}})
            result = await client.fetch_quote("AAPL")
            assert result is not None
            assert "Global Quote" in result

    @pytest.mark.asyncio
    async def test_fetch_quote_all_keys_fail(self):
        client = StockAPIClient(["bad1", "bad2"])
        with aioresponses() as m:
            m.get(AV_URL, payload={"Information": "rate limited"})
            m.get(AV_URL, payload={"Error Message": "invalid"})
            result = await client.fetch_quote("AAPL")
            assert result is None

    @pytest.mark.asyncio
    async def test_fetch_overview(self):
        client = StockAPIClient(["key1"])
        with aioresponses() as m:
            m.get(AV_URL, payload={"Name": "Apple Inc", "Symbol": "AAPL"})
            result = await client.fetch_overview("AAPL")
            assert result["Name"] == "Apple Inc"

    @pytest.mark.asyncio
    async def test_fetch_daily(self):
        client = StockAPIClient(["key1"])
        with aioresponses() as m:
            m.get(
                AV_URL,
                payload={
                    "Time Series (Daily)": {"2024-01-01": {"1. open": "150"}}
                },
            )
            result = await client.fetch_daily("AAPL")
            assert "2024-01-01" in result

    @pytest.mark.asyncio
    async def test_fetch_intraday(self):
        client = StockAPIClient(["key1"])
        with aioresponses() as m:
            m.get(
                AV_URL,
                payload={
                    "Time Series (5min)": {
                        "2024-01-01 10:00:00": {"1. open": "150"}
                    }
                },
            )
            result = await client.fetch_intraday("AAPL")
            assert "2024-01-01 10:00:00" in result
