from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import discord

    from bot.state.muted import MutedState


async def send_message(
    content: str | discord.Embed,
    message: discord.Message,
    muted_state: MutedState,
) -> None:
    guild_id = str(message.guild.id) if message.guild else None
    if guild_id and muted_state.is_muted(guild_id):
        return
    await message.channel.send(content)


async def send_to_channel(
    content: str | discord.Embed,
    channel: discord.TextChannel,
    guild_id: str | None,
    muted_state: MutedState,
) -> None:
    if guild_id and muted_state.is_muted(guild_id):
        return
    await channel.send(content)
