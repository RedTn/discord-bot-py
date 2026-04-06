from unittest.mock import AsyncMock, MagicMock

import pytest

from bot.cogs.alerts import AlertsCog, parse_mention
from bot.state.muted import MutedState
from bot.state.watch import WatchState


class TestParseMention:
    def test_parses_mention_with_excl(self):
        assert parse_mention("<@!12345>") == "12345"

    def test_parses_mention_without_excl(self):
        assert parse_mention("<@12345>") == "12345"

    def test_returns_none_for_non_mention(self):
        assert parse_mention("hello") is None

    def test_returns_none_for_empty(self):
        assert parse_mention("") is None


@pytest.fixture
def watch_state():
    return WatchState()


@pytest.fixture
def muted_state():
    return MutedState()


@pytest.fixture
def bot(watch_state, muted_state):
    b = MagicMock()
    b.muted_state = muted_state
    b.watch_state = watch_state
    b.wait_until_ready = AsyncMock()
    b.loop = AsyncMock()
    return b


@pytest.fixture
def ctx():
    c = MagicMock()
    c.guild = MagicMock()
    c.guild.id = 123
    c.channel = MagicMock()
    c.channel.id = 456
    c.send = AsyncMock()
    c.message = MagicMock()
    c.message.mentions = []
    return c


@pytest.fixture
async def cog(bot):
    """Create AlertsCog with the background task stopped (not needed for unit tests)."""
    c = AlertsCog(bot)
    c.check_watches.cancel()
    return c


class TestAlertCommand:
    @pytest.mark.asyncio
    async def test_adds_watch(self, cog, ctx, watch_state):
        user1 = MagicMock()
        user1.id = 111
        ctx.message.mentions = [user1]
        await cog.alert.callback(cog, ctx, game="Chess <@!111>")
        watches = watch_state.get_all()
        assert len(watches) == 1
        assert watches[0]["game"] == "Chess"
        assert watches[0]["player_ids"] == ["111"]

    @pytest.mark.asyncio
    async def test_strips_mentions_from_game_name(self, cog, ctx, watch_state):
        user1 = MagicMock()
        user1.id = 111
        user2 = MagicMock()
        user2.id = 222
        ctx.message.mentions = [user1, user2]
        await cog.alert.callback(cog, ctx, game="Gloomhaven <@!111> <@222>")
        watches = watch_state.get_all()
        assert watches[0]["game"] == "Gloomhaven"

    @pytest.mark.asyncio
    async def test_alert_no_guild(self, cog, ctx, watch_state):
        ctx.guild = None
        await cog.alert.callback(cog, ctx, game="Chess")
        assert watch_state.get_all() == []

    @pytest.mark.asyncio
    async def test_alert_no_mentions(self, cog, ctx, watch_state):
        await cog.alert.callback(cog, ctx, game="Chess")
        assert watch_state.get_all() == []


class TestRemoveAlertsCommand:
    @pytest.mark.asyncio
    async def test_removes_all(self, cog, ctx, watch_state):
        watch_state.add(["1"], "A", "g1", "c1")
        watch_state.add(["2"], "B", "g2", "c2")
        await cog.removealerts.callback(cog, ctx)
        assert watch_state.get_all() == []
        ctx.send.assert_awaited()
