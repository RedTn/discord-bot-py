import re

import pytest
from aioresponses import aioresponses

from bot.services.joke_api import fetch_dark_joke, fetch_random_joke

DARK_JOKE_URL = re.compile(r"^https://v2\.jokeapi\.dev/joke/Dark.*$")


class TestFetchRandomJoke:
    @pytest.mark.asyncio
    async def test_returns_setup_and_punchline(self):
        with aioresponses() as m:
            m.get(
                "https://official-joke-api.appspot.com/jokes/random",
                payload={"setup": "Why?", "punchline": "Because."},
            )
            result = await fetch_random_joke()
            assert result == ("Why?", "Because.")

    @pytest.mark.asyncio
    async def test_returns_none_on_error(self):
        with aioresponses() as m:
            m.get(
                "https://official-joke-api.appspot.com/jokes/random",
                status=500,
            )
            result = await fetch_random_joke()
            assert result is None


class TestFetchDarkJoke:
    @pytest.mark.asyncio
    async def test_returns_setup_and_delivery(self):
        with aioresponses() as m:
            m.get(
                DARK_JOKE_URL,
                payload={"setup": "Dark setup", "delivery": "Dark delivery"},
            )
            result = await fetch_dark_joke()
            assert result == ("Dark setup", "Dark delivery")

    @pytest.mark.asyncio
    async def test_returns_none_on_error(self):
        with aioresponses() as m:
            m.get(
                DARK_JOKE_URL,
                status=500,
            )
            result = await fetch_dark_joke()
            assert result is None
