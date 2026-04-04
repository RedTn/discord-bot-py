import uuid
from dataclasses import dataclass


@dataclass
class WatchEntry:
    id: str
    player_ids: list[str]
    game: str
    guild_id: str
    channel_id: str


class WatchState:
    def __init__(self) -> None:
        self._watches: list[WatchEntry] = []

    def add(
        self,
        player_ids: list[str],
        game: str,
        guild_id: str,
        channel_id: str,
    ) -> str:
        entry = WatchEntry(
            id=str(uuid.uuid4()),
            player_ids=player_ids,
            game=game,
            guild_id=guild_id,
            channel_id=channel_id,
        )
        self._watches.append(entry)
        return entry.id

    def remove(self, watch_id: str) -> None:
        self._watches = [w for w in self._watches if w.id != watch_id]

    def remove_all(self) -> None:
        self._watches.clear()

    def get_all(self) -> list[dict]:
        return [
            {
                "id": w.id,
                "player_ids": w.player_ids,
                "game": w.game,
                "guild_id": w.guild_id,
                "channel_id": w.channel_id,
            }
            for w in self._watches
        ]
