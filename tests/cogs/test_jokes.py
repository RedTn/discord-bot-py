from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from bot.cogs.jokes import JokesCog


@pytest.fixture
def bot():
    b = MagicMock()
    b.muted_state = MagicMock()
    b.muted_state.is_muted.return_value = False
    return b


@pytest.fixture
def ctx():
    c = MagicMock()
    c.guild = MagicMock()
    c.guild.id = 123
    c.send = AsyncMock()
    return c


class TestJokeCommand:
    @pytest.mark.asyncio
    @patch("bot.cogs.jokes.fetch_random_joke", return_value=("Setup", "Punchline"))
    async def test_joke_sends_setup_and_spoiler_punchline(self, mock_fetch, bot, ctx):
        cog = JokesCog(bot)
        await cog.joke.callback(cog, ctx)
        calls = [c.args[0] for c in ctx.send.call_args_list]
        assert "Setup" in calls
        assert "||Punchline||" in calls

    @pytest.mark.asyncio
    @patch("bot.cogs.jokes.fetch_random_joke", return_value=None)
    async def test_joke_handles_api_failure(self, mock_fetch, bot, ctx):
        cog = JokesCog(bot)
        await cog.joke.callback(cog, ctx)
        ctx.send.assert_awaited_once()


class TestNjokeCommand:
    @pytest.mark.asyncio
    @patch("bot.cogs.jokes.fetch_dark_joke", return_value=("Dark", "Delivery"))
    async def test_njoke_sends_setup_and_spoiler(self, mock_fetch, bot, ctx):
        cog = JokesCog(bot)
        await cog.njoke.callback(cog, ctx)
        calls = [c.args[0] for c in ctx.send.call_args_list]
        assert "Dark" in calls
        assert "||Delivery||" in calls

    @pytest.mark.asyncio
    @patch("bot.cogs.jokes.fetch_dark_joke", return_value=None)
    async def test_njoke_handles_api_failure(self, mock_fetch, bot, ctx):
        cog = JokesCog(bot)
        await cog.njoke.callback(cog, ctx)
        ctx.send.assert_awaited_once()
