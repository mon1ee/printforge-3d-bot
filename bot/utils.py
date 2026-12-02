from aiogram.exceptions import TelegramBadRequest
from aiogram.types import CallbackQuery, InlineKeyboardMarkup


async def show_screen(callback: CallbackQuery, text: str, keyboard: InlineKeyboardMarkup) -> None:
    """Replace current message content with a new screen."""
    try:
        await callback.message.edit_text(text, parse_mode="HTML", reply_markup=keyboard)
    except TelegramBadRequest:
        # Button pressed twice: content is already the same
        pass


def is_meaningful_text(text: str) -> bool:
    """Basic protection from junk input like '.' or '!!!'."""
    return len(text) >= 2 and any(ch.isalnum() for ch in text)