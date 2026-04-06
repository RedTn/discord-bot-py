from unittest.mock import AsyncMock, MagicMock

import pytest

from bot.state.muted import MutedState
from bot.utils.messaging import send_message, send_to_channel


class TestSendMessage:
    @pytest.fixture
    def muted_state(self):
        return MutedState()

    @pytest.fixture
    def message(self):
        msg = MagicMock()
        msg.guild = MagicMock()
        msg.guild.id = 123
        msg.channel = MagicMock()
        msg.channel.send = AsyncMock()
        return msg

    @pytest.mark.asyncio
    async def test_sends_when_not_muted(self, muted_state, message):
        await send_message("hello", message, muted_state)
        message.channel.send.assert_awaited_once_with("hello")

    @pytest.mark.asyncio
    async def test_does_not_send_when_muted(self, muted_state, message):
        muted_state.add(str(message.guild.id))
        await send_message("hello", message, muted_state)
        message.channel.send.assert_not_awaited()

    @pytest.mark.asyncio
    async def test_sends_when_no_guild(self, muted_state, message):
        message.guild = None
        await send_message("hello", message, muted_state)
        message.channel.send.assert_awaited_once_with("hello")


class TestSendToChannel:
    @pytest.fixture
    def muted_state(self):
        return MutedState()

    @pytest.fixture
    def channel(self):
        ch = MagicMock()
        ch.send = AsyncMock()
        return ch

    @pytest.mark.asyncio
    async def test_sends_when_not_muted(self, muted_state, channel):
        await send_to_channel("hi", channel, "g1", muted_state)
        channel.send.assert_awaited_once_with("hi")

    @pytest.mark.asyncio
    async def test_does_not_send_when_muted(self, muted_state, channel):
        muted_state.add("g1")
        await send_to_channel("hi", channel, "g1", muted_state)
        channel.send.assert_not_awaited()
