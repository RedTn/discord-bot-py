import logging

import aiohttp

logger = logging.getLogger(__name__)

BASE_URL = "https://www.alphavantage.co/query"
API_ERROR_FIELDS = ("Information", "Error Message", "Note")


class StockAPIClient:
    def __init__(self, keys: list[str]) -> None:
        if not keys:
            raise ValueError("At least one Alpha Vantage API key is required")
        self._keys = keys
        self._current_index = 0

    def _next_key(self) -> str:
        key = self._keys[self._current_index % len(self._keys)]
        self._current_index = (self._current_index + 1) % len(self._keys)
        return key

    async def _fetch_with_rotation(self, params: dict) -> dict | None:
        for i in range(len(self._keys)):
            key = self._next_key()
            url_params = {**params, "apikey": key}
            try:
                async with aiohttp.ClientSession() as session:
                    async with session.get(BASE_URL, params=url_params) as resp:
                        data = await resp.json()
                        api_error = next(
                            (data[f] for f in API_ERROR_FIELDS if f in data),
                            None,
                        )
                        if api_error:
                            logger.warning(
                                "Key %d/%d: %s", i + 1, len(self._keys), api_error
                            )
                            continue
                        return data
            except Exception as e:
                logger.warning("Key %d/%d: %s", i + 1, len(self._keys), e)
        return None

    async def fetch_quote(self, symbol: str) -> dict | None:
        return await self._fetch_with_rotation(
            {"function": "GLOBAL_QUOTE", "symbol": symbol}
        )

    async def fetch_overview(self, symbol: str) -> dict | None:
        return await self._fetch_with_rotation(
            {"function": "OVERVIEW", "symbol": symbol}
        )

    async def fetch_daily(self, symbol: str) -> dict | None:
        data = await self._fetch_with_rotation(
            {
                "function": "TIME_SERIES_DAILY",
                "outputsize": "compact",
                "symbol": symbol,
            }
        )
        if data:
            return data.get("Time Series (Daily)")
        return None

    async def fetch_intraday(self, symbol: str) -> dict | None:
        interval = "5min"
        data = await self._fetch_with_rotation(
            {
                "function": "TIME_SERIES_INTRADAY",
                "interval": interval,
                "symbol": symbol,
            }
        )
        if data:
            return data.get(f"Time Series ({interval})")
        return None
