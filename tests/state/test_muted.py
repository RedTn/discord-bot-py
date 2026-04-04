from bot.state.muted import MutedState


class TestMutedState:
    def test_initially_empty(self):
        state = MutedState()
        assert state.is_muted("123") is False

    def test_add_muted(self):
        state = MutedState()
        state.add("123")
        assert state.is_muted("123") is True

    def test_add_duplicate_is_idempotent(self):
        state = MutedState()
        state.add("123")
        state.add("123")
        assert len(state._guilds) == 1

    def test_remove_muted(self):
        state = MutedState()
        state.add("123")
        state.remove("123")
        assert state.is_muted("123") is False

    def test_remove_nonexistent_is_noop(self):
        state = MutedState()
        state.remove("999")
        assert state.is_muted("999") is False
