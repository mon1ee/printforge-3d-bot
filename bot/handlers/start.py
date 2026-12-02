from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from keyboards import back_to_menu_keyboard, main_menu_keyboard
from texts import WELCOME_TEXT
from utils import show_screen

router = Router()


@router.message(Command("start", "menu"))
async def cmd_start_or_menu(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(WELCOME_TEXT, reply_markup=main_menu_keyboard())


@router.callback_query(F.data == "back_to_menu")
async def back_to_menu(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    await state.clear()
    await show_screen(callback, WELCOME_TEXT, main_menu_keyboard())