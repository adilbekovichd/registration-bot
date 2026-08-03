from aiogram.types import KeyboardButton, ReplyKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder, ReplyKeyboardBuilder


def get_phone_keyboard() -> ReplyKeyboardMarkup:
    """Telefon raqamni avtomatik yuborish uchun tugma (Telegram kontakt orqali)."""
    builder = ReplyKeyboardBuilder()
    builder.add(KeyboardButton(text="📱 Telefon raqamni yuborish", request_contact=True))
    return builder.as_markup(resize_keyboard=True, one_time_keyboard=True)


def get_class_keyboard():
    """1-sinfdan 8-sinfgacha inline tugmalar."""
    builder = InlineKeyboardBuilder()
    for i in range(1, 9):
        builder.button(text=f"{i}-sinf", callback_data=f"sinf_{i}")
    builder.adjust(4, 4)
    return builder.as_markup()
