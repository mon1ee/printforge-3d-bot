import os

from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID_RAW = os.getenv("ADMIN_ID", "")

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN is missing in .env file")

if ADMIN_ID_RAW.strip():
    try:
        ADMIN_ID = int(ADMIN_ID_RAW.strip())
    except ValueError:
        raise ValueError("ADMIN_ID must be a number, e.g. 123456789")
else:
    ADMIN_ID = None