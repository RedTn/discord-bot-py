from bot.utils.mentions import mention_user, mention_users


class TestMentions:
    def test_mention_single_user(self):
        assert mention_user("12345") == "<@!12345>"

    def test_mention_users_list(self):
        result = mention_users(["111", "222"])
        assert result == "<@!111>, <@!222>"

    def test_mention_users_empty(self):
        assert mention_users([]) == ""

    def test_mention_users_single(self):
        assert mention_users(["42"]) == "<@!42>"
