import aiohttp

RANDOM_JOKE_URL = "https://official-joke-api.appspot.com/jokes/random"
DARK_JOKE_URL = (
    "https://v2.jokeapi.dev/joke/Dark"
    "?blacklistFlags=nsfw,religious,political,sexist,explicit&type=twopart"
)


async def fetch_random_joke() -> tuple[str, str] | None:
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(RANDOM_JOKE_URL) as resp:
                if resp.status != 200:
                    return None
                data = await resp.json()
                return (data["setup"], data["punchline"])
    except Exception:
        return None


async def fetch_dark_joke() -> tuple[str, str] | None:
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(DARK_JOKE_URL) as resp:
                if resp.status != 200:
                    return None
                data = await resp.json()
                return (data["setup"], data["delivery"])
    except Exception:
        return None
