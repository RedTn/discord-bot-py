from bot.state.watch import WatchState


class TestWatchState:
    def test_initially_empty(self):
        state = WatchState()
        assert state.get_all() == []

    def test_add_watch_returns_id(self):
        state = WatchState()
        watch_id = state.add(
            player_ids=["1", "2"], game="Gloomhaven", guild_id="g1", channel_id="c1"
        )
        assert isinstance(watch_id, str)
        assert len(watch_id) > 0

    def test_add_watch_stores_entry(self):
        state = WatchState()
        state.add(player_ids=["1"], game="Chess", guild_id="g1", channel_id="c1")
        watches = state.get_all()
        assert len(watches) == 1
        assert watches[0]["game"] == "Chess"
        assert watches[0]["player_ids"] == ["1"]
        assert watches[0]["guild_id"] == "g1"
        assert watches[0]["channel_id"] == "c1"

    def test_remove_watch_by_id(self):
        state = WatchState()
        wid = state.add(player_ids=["1"], game="Chess", guild_id="g1", channel_id="c1")
        state.remove(wid)
        assert state.get_all() == []

    def test_remove_nonexistent_is_noop(self):
        state = WatchState()
        state.remove("nonexistent")
        assert state.get_all() == []

    def test_remove_all(self):
        state = WatchState()
        state.add(player_ids=["1"], game="A", guild_id="g1", channel_id="c1")
        state.add(player_ids=["2"], game="B", guild_id="g2", channel_id="c2")
        state.remove_all()
        assert state.get_all() == []
