# Telegram Project Bot

A Telegram bot project built with Python and PyTelegramBotAPI.

## Features

- `/start` — Start the bot
- `/help` and `/support` — Help commands
- `/news` — News links
- `/menu` — Main menu
- `/movie` — Search for a movie by name
- `/music` — Search for music
- `/media` — Send images, videos, audio, and documents
- `/api` — Get movie information by ID

## APIs

This project uses:

- MoviesAPI — Movie information
- iTunes Search API — Music information

## Requirements

- Python 3.x
- PyTelegramBotAPI
- Requests
- python-dotenv

## Installation

Install the required packages:

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the root directory:

```env
TELEGRAM_BOT_TOKEN=your_bot_token_here
```

The `.env` file contains the Telegram bot token and should never be committed to GitHub.

## Project Structure

```text
telegram_project/
│
├── src/
│   ├── app.py
│   ├── app_api.py
│   ├── app_callback.py
│   ├── call_api_bot.py
│   └── base.py
│
├── media/
│   ├── pic.jpg
│   ├── project_video.mp4
│   ├── project_audio.m4a
│   └── Perimeter_Area_Volume.pdf
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Notes

The project contains separate bot modules for practicing different Telegram Bot API features.