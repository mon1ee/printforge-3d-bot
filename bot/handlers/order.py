from aiogram import F, Router
from aiogram.exceptions import TelegramBadRequest, TelegramForbiddenError
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

import config
from keyboards import back_to_menu_keyboard, cancel_keyboard, main_menu_keyboard
from states import OrderStates
from texts import (
    ORDER_ASK_CONTACT,
    ORDER_ASK_NAME,
    ORDER_ASK_TASK,
    ORDER_RETRY_CONTACT,
    ORDER_RETRY_NAME,
    ORDER_RETRY_TASK,
    WELCOME_TEXT,
)
from utils import is_meaningful_text, show_screen

router = Router()


@router.callback_query(F.data == "order_start")
async def start_order(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    await state.set_state(OrderStates.name)
    await show_screen(callback, ORDER_ASK_NAME, cancel_keyboard())


@router.message(OrderStates.name)
async def save_name(message: Message, state: FSMContext):
    text = (message.text or "").strip()
    if not is_meaningful_text(text):
        await message.answer(ORDER_RETRY_NAME)
        return
    await state.update_data(name=text)
    await state.set_state(OrderStates.task)
    await message.answer(ORDER_ASK_TASK, parse_mode="HTML", reply_markup=cancel_keyboard())


@router.message(OrderStates.task)
async def save_task(message: Message, state: FSMContext):
    text = (message.text or "").strip()
    if not is_meaningful_text(text):
        await message.answer(ORDER_RETRY_TASK)
        return
    await state.update_data(task=text)
    await state.set_state(OrderStates.contact)
    await message.answer(ORDER_ASK_CONTACT, parse_mode="HTML", reply_markup=cancel_keyboard())


@router.message(OrderStates.contact)
async def save_contact(message: Message, state: FSMContext):
    text = (message.text or "").strip()
    if not is_meaningful_text(text):
        await message.answer(ORDER_RETRY_CONTACT)
        return
    await state.update_data(contact=text)
    data = await state.get_data()
    await state.clear()

    admin_text = (
        "📨 New request from bot\n"
        f"Name: {data['name']}\n"
        f"Task: {data['task']}\n"
        f"Contact: {data['contact']}\n"
        f"User ID: {message.from_user.id}"
    )

    if config.ADMIN_ID is None:
        print("Warning: ADMIN_ID is not set, request not forwarded")
    else:
        try:
            await message.bot.send_message(config.ADMIN_ID, admin_text)
        except (TelegramBadRequest, TelegramForbiddenError):
            print(
                "Warning: cannot send request to admin. "
                "Check ADMIN_ID and make sure the admin started the bot"
            )

    summary = (
        "✅ Request received!\n"
        "\n"
        f"Name: {data['name']}\n"
        f"Task: {data['task']}\n"
        f"Contact: {data['contact']}\n"
        "\n"
        "Our manager will contact you soon."
    )
    await message.answer(summary, reply_markup=back_to_menu_keyboard())


@router.callback_query(F.data == "order_cancel")
async def cancel_order(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    await state.clear()
    await show_screen(callback, WELCOME_TEXT, main_menu_keyboard())