from aiogram.fsm.state import State, StatesGroup


class OrderStates(StatesGroup):
    name = State()
    task = State()
    contact = State()