# Telegram Quote Bot

A simple Telegram bot built with Python that lets users discover and search inspirational quotes using the [DummyJSON Quotes API](https://dummyjson.com/docs/quotes).

## Features

- **Random quotes:** Choose how many random quotes you want to receive.
- **Search quotes:** Search quotes by a keyword or an author's name.
- **All quotes:** Display the quotes retrieved by the bot.
- **Help menu:** View instructions and contact options.

## Tech Stack

- Python
- [pyTelegramBotAPI](https://pypi.org/project/pyTelegramBotAPI/)
- [Requests](https://pypi.org/project/requests/)
- [DummyJSON Quotes API](https://dummyjson.com/docs/quotes)

## Project Structure

```text
HM_TelegramBot_project/
├── SRC/
│   ├── app.py          # Telegram bot handlers and polling
│   ├── app_api.py      # Requests to the Quotes API
│   └── base.py         # Reads the Telegram bot token from environment
├── .gitignore
├── README.md
└── requirements.txt
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
cd YOUR-REPOSITORY
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set your Telegram bot token

Create a bot with [@BotFather](https://t.me/BotFather) and copy its token.

Set the token as an environment variable.

**Windows (PowerShell):**

```powershell
$env:TELEGRAM_BOT_TOKEN="YOUR_BOT_TOKEN"
```

**macOS / Linux:**

```bash
export TELEGRAM_BOT_TOKEN="YOUR_BOT_TOKEN"
```

Keep your token private. Never commit it to GitHub.

### 5. Run the bot

From the project root, run:

```bash
python SRC/app.py
```

Open your bot in Telegram and send `/start`.

## Bot Commands

| Command | Description |
| --- | --- |
| `/start` | Start the bot and display the main menu. |
| `/all_quote` | Get the available quotes. |

The main menu also provides **Random**, **Search**, and **Help** options.

## API

This project uses the [DummyJSON Quotes API](https://dummyjson.com/docs/quotes) to retrieve quote text and author information.

## Notes

- The bot needs an active internet connection to communicate with Telegram and the Quotes API.
- The bot token is read from the `TELEGRAM_BOT_TOKEN` environment variable.
