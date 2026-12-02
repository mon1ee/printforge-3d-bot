from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery

from keyboards import back_to_menu_keyboard
from texts import FAQ_TEXT
from utils import show_screen

router = Router()


@router.callback_query(F.data == "menu_faq")
async def show_faq(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    await state.clear()
    await show_screen(callback, FAQ_TEXT, back_to_menu_keyboard())