from aiogram import Router
from aiogram.types import Message

from texts import UNKNOWN_MESSAGE_TEXT

router = Router()


@router.message()
async def unknown_message(message: Message):
    await message.answer(UNKNOWN_MESSAGE_TEXT)