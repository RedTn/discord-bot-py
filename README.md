# Discord Bot (Python)

Personal Discord bot rewritten in Python using discord.py.

## Prerequisites

- Python 3.12+
- [Poetry](https://python-poetry.org/docs/#installation) (dependency manager)

## Getting Started

### 1. Clone and install

```bash
git clone <your-repo-url> discord-bot-py
cd discord-bot-py
poetry install
```

This creates a virtualenv and installs all runtime + dev dependencies from `pyproject.toml` / `poetry.lock`.

### 2. Configure environment

```bash
cp .env.example .env
```

Edit `.env` and fill in:
- `DISCORD_BOT_TOKEN` -- your bot token from the [Discord Developer Portal](https://discord.com/developers/applications)
- `STOCK_API_KEYS` -- (optional) comma-separated Alpha Vantage API keys for `!quote`

### 3. Run the bot

```bash
poetry run python -m bot.main
```

## Development

### Running tests

```bash
# Full test suite
poetry run pytest -v

# Single test file
poetry run pytest tests/state/test_muted.py -v

# With coverage (if pytest-cov is installed)
poetry run pytest --cov=bot -v
```

### Code formatting (black)

Black is the project formatter. It uses the default recommended settings (line-length 88, configured in `pyproject.toml`).

```bash
# Format all code
poetry run black bot/ tests/

# Check formatting without changing files (useful in CI)
poetry run black --check bot/ tests/

# Show what would change
poetry run black --diff bot/ tests/
```

### Linting (flake8)

Flake8 is configured in `.flake8` with settings compatible with black (line-length 88, E203/W503 ignored).

```bash
# Lint all code
poetry run flake8 bot/ tests/
```

### Adding a new command

1. Choose or create a Cog in `bot/cogs/` (group related commands together)
2. Add a method decorated with `@commands.command(name="yourcommand")`
3. Write tests in `tests/cogs/test_yourcog.py`
4. If it needs a new external service, add it under `bot/services/` with its own tests

### Project structure

```
bot/
  main.py          -- Entry point, Bot subclass, loads all cog extensions
  config.py        -- Reads .env variables
  cogs/            -- Discord command groups (Cogs)
    jokes.py       -- !joke, !njoke
    stocks.py      -- !quote
    alerts.py      -- !alert, !removealerts + background poller
    moderation.py  -- !mute, !unmute
    fun.py         -- Easter eggs, table flip, shrek, phrase triggers
  services/        -- External API clients (no Discord dependency)
    joke_api.py    -- Joke API HTTP clients
    stock_api.py   -- Alpha Vantage client with key rotation
  state/           -- In-memory state (no persistence)
    muted.py       -- Muted guild tracking
    watch.py       -- Game watch alert tracking
  utils/           -- Shared helpers
    messaging.py   -- Mute-aware message sending
    mentions.py    -- User mention formatting
tests/             -- Mirrors bot/ structure
```

### Adding dependencies

```bash
# Runtime dependency
poetry add some-package

# Dev-only dependency
poetry add --group dev some-dev-package
```

## Bot Commands

| Command | Description |
|---------|-------------|
| `!joke` | Random joke from official-joke-api |
| `!njoke` | Random dark joke from jokeapi.dev |
| `!quote <symbol> [intraday]` | Stock quote + chart from Alpha Vantage |
| `!alert <game> @user1 @user2` | Alert when all mentioned players are online |
| `!removealerts` | Remove all active game alerts |
| `!mute` | Mute bot responses in this server |
| `!unmute` | Unmute bot responses in this server |
| `!shrek` | Shrek ASCII art |
| `!help` | List all available commands |

The bot also responds to certain phrases (e.g., table flip) via message listeners.

## Discord Bot Setup

If you need to create a new bot application:

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Create a new application and add a Bot
3. Enable these **Privileged Gateway Intents**: Message Content, Server Members, Presence
4. Generate an invite link with `bot` scope and `Send Messages`, `Read Message History` permissions
5. Copy the bot token into your `.env`
