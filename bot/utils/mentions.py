def mention_user(user_id: str) -> str:
    return f"<@!{user_id}>"


def mention_users(user_ids: list[str]) -> str:
    return ", ".join(mention_user(uid) for uid in user_ids)
