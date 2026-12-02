from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def main_menu_keyboard() -> InlineKeyboardMarkup:
    """Main menu buttons shown under the welcome message."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🛠 Services", callback_data="menu_services")],
            [InlineKeyboardButton(text="❓ FAQ", callback_data="menu_faq")],
            [InlineKeyboardButton(text="📩 New request", callback_data="order_start")],
        ]
    )


def back_to_menu_keyboard() -> InlineKeyboardMarkup:
    """Single button to return to the main menu."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="⬅️ Back to menu", callback_data="back_to_menu")],
        ]
    )


def cancel_keyboard() -> InlineKeyboardMarkup:
    """Cancel button shown on every form step."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="❌ Cancel", callback_data="order_cancel")],
        ]
    )