# NullWatch

A Telegram bot that monitors multiple servers in real time — CPU, RAM, disk, temperature, uptime, and service status — via SSH.

## Features

- Real-time stats from local and remote servers
- Docker container status check
- Admin-only access (single authorized Telegram user)
- Parallel data collection with ThreadPoolExecutor
- Reply keyboard menu system (Status / Docker / CVE)

## Requirements

- Python 3.9+
- A Telegram bot token (from [@BotFather](https://t.me/BotFather))
- SSH access to the servers you want to monitor

## Setup

1. Clone this repository
2. Create a virtual environment and install dependencies:

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

3. Copy the environment template and fill in your values:

```bash
cp .env.example .env
nano .env
```

4. Run the bot:

```bash
python bot.py
```

## Configuration

All credentials and server addresses are stored in `.env` (never committed to git).

The `SERVERS` dictionary in `config.py` maps friendly names to SSH credentials loaded from environment variables. Add or remove entries to match your own infrastructure.

## Project Structure

```
nullwatch/
├── bot.py              # Telegram bot entry point
├── homelab.py          # Server monitoring functions (local + SSH)
├── keyboard.py         # Reply keyboard layouts
├── config.py           # Environment variable loader + server map
├── requirements.txt    # Python dependencies
├── .env.example        # Template for credentials
└── .env                # Your actual credentials (git-ignored)
```

## Status

Under active development. The menu system and monitoring commands work. Additional features (CVE checking, service restart controls) are in progress.
