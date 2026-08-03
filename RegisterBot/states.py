from aiogram.fsm.state import State, StatesGroup


class Registration(StatesGroup):
    waiting_for_phone = State()
    waiting_for_ism = State()
    waiting_for_familiya = State()
    waiting_for_sinf = State()
    waiting_for_manzil = State()
