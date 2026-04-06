from unittest.mock import AsyncMock, MagicMock

import pytest

from bot.cogs.fun import FunCog, match_phrase
from bot.state.muted import MutedState


class TestMatchPhrase:
    def test_exact_match(self):
        assert match_phrase("john is gay") == "agreed"

    def test_marks_peepee(self):
        assert match_phrase("mark's peepee") == "very small"

    def test_table_flip_v1(self):
        result = match_phrase("(╯°□°）╯︵ ┻━┻")
        assert result == "┬─┬ ノ( ゜-゜ノ)"

    def test_table_flip_v2(self):
        result = match_phrase("(╯°□°)╯︵ ┻━┻")
        assert result == "┬─┬ ノ( ゜-゜ノ)"

    def test_private_best_kiddo(self):
        assert match_phrase("who is the best kiddo?") == "Naynay!"

    def test_private_reddy_wear(self):
        result = match_phrase("what does reddy want to wear today?")
        assert result == "tanks and shorts all day err day!"

    def test_no_match(self):
        assert match_phrase("hello world") is None

    def test_case_insensitive(self):
        assert match_phrase("JOHN IS GAY") == "agreed"


@pytest.fixture
def muted_state():
    return MutedState()


@pytest.fixture
def bot(muted_state):
    b = MagicMock()
    b.muted_state = muted_state
    b.user = MagicMock()
    b.user.id = 999
    return b


@pytest.fixture
def ctx():
    c = MagicMock()
    c.send = AsyncMock()
    return c


class TestShrekCommand:
    @pytest.mark.asyncio
    async def test_sends_shrek(self, bot, ctx):
        cog = FunCog(bot)
        await cog.shrek.callback(cog, ctx)
        ctx.send.assert_awaited_once()
        assert "shrek is love" in ctx.send.call_args.args[0]
