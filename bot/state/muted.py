class MutedState:
    def __init__(self) -> None:
        self._guilds: set[str] = set()

    def add(self, guild_id: str) -> None:
        self._guilds.add(guild_id)

    def remove(self, guild_id: str) -> None:
        self._guilds.discard(guild_id)

    def is_muted(self, guild_id: str) -> bool:
        return guild_id in self._guilds
