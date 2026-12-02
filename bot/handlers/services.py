from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery

from keyboards import back_to_menu_keyboard
from texts import SERVICES_TEXT
from utils import show_screen

router = Router()


@router.callback_query(F.data == "menu_services")
async def show_services(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    await state.clear()
    await show_screen(callback, SERVICES_TEXT, back_to_menu_keyboard())