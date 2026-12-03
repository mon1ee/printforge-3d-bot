# PrintForge 3D — Telegram Bot
# PrintForge 3D — Telegram Bot

![Python](https://shields.io)
![aiogram](https://shields.io)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

A demo Telegram bot for a fictional 3D printing studio...

A demo Telegram bot for a fictional 3D printing studio.
Built as a portfolio project to practice aiogram 3: inline menus,
screen-style navigation, a step-by-step request form (FSM)
and admin notifications.

## Screenshots

| Main Menu | Services | Order Confirmation |
| :---: | :---: | :---: |
| ![Main Menu](screenshots/main_menu.png) | ![Services](screenshots/services.png) | ![Order Confirmation](screenshots/order_done.png) |

## Features

- Main menu with inline buttons: Services, FAQ, New request
- Screen-style navigation: one message is edited instead of sending new ones
- Step-by-step request form: name, task, contact
- Cancel button and basic protection from junk input
- Completed requests are forwarded to an admin in Telegram
- All bot texts live in one file and are easy to edit

## Tech stack

- Python 3.10+
- aiogram 3
- python-dotenv

## Project structure

```text
printforge-3d-bot/
├── bot/
│   ├── handlers/
│   │   ├── __init__.py   # router order
│   │   ├── start.py      # /start, /menu, back button
│   │   ├── services.py   # Services screen
│   │   ├── faq.py        # FAQ screen
│   │   ├── order.py      # request form and admin notification
│   │   └── fallback.py   # reply to unknown input
│   ├── config.py         # loads .env
│   ├── keyboards.py      # inline keyboards
│   ├── main.py           # entry point
│   ├── states.py         # FSM states of the form
│   ├── texts.py          # all bot texts
│   └── utils.py          # shared helpers
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup

1. Create a bot with @BotFather and copy the token.
2. Copy `.env.example` to `.env` and fill in the values:
   - `BOT_TOKEN` — token from BotFather
   - `ADMIN_ID` — numeric Telegram ID of the admin who receives requests
3. Create a virtual environment and install dependencies:

```text
python3 -m venv venv
source venv/bin/activate   # macOS / Linux
venv\Scripts\activate      # Windows
pip install -r requirements.txt
```

4. Run the bot:

```text
python bot/main.py
```

## Bot commands

- `/start` — start the bot and show the main menu
- `/menu` — return to the main menu from anywhere

## Note

PrintForge 3D is a fictional studio. All texts, services and prices
are for demonstration purposes only.

(Jay, Jay, J-J-J-Jay, heute ist Bunnyparty)
