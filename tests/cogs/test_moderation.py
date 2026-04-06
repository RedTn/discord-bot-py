from unittest.mock import AsyncMock, MagicMock

import pytest

from bot.cogs.moderation import ModerationCog
from bot.state.muted import MutedState


@pytest.fixture
def muted_state():
    return MutedState()


@pytest.fixture
def bot(muted_state):
    b = MagicMock()
    b.muted_state = muted_state
    return b


@pytest.fixture
def ctx():
    c = MagicMock()
    c.guild = MagicMock()
    c.guild.id = 123
    c.send = AsyncMock()
    return c


class TestMuteCommand:
    @pytest.mark.asyncio
    async def test_mute_adds_guild(self, bot, ctx, muted_state):
        cog = ModerationCog(bot)
        await cog.mute.callback(cog, ctx)
        assert muted_state.is_muted("123")
        ctx.send.assert_awaited_once_with("Alright, I'm muted.")

    @pytest.mark.asyncio
    async def test_mute_no_guild(self, bot, ctx, muted_state):
        ctx.guild = None
        cog = ModerationCog(bot)
        await cog.mute.callback(cog, ctx)
        assert not muted_state.is_muted("123")


class TestUnmuteCommand:
    @pytest.mark.asyncio
    async def test_unmute_removes_guild(self, bot, ctx, muted_state):
        muted_state.add("123")
        cog = ModerationCog(bot)
        await cog.unmute.callback(cog, ctx)
        assert not muted_state.is_muted("123")
        ctx.send.assert_awaited_once_with("Woohoo, I'm unmuted.")
