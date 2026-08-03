import os

from aiogram import Router
from aiogram.filters import Command
from aiogram.types import FSInputFile, Message

from config import ADMIN_IDS, EXCEL_PATH

router = Router()


@router.message(Command("data"))
async def cmd_data(message: Message) -> None:
    if message.from_user.id not in ADMIN_IDS:
        await message.answer("⛔️ Bu buyruqdan foydalanish uchun ruxsatingiz yo'q.")
        return

    if not os.path.exists(EXCEL_PATH):
        await message.answer("Hozircha hech qanday ro'yxatdan o'tish mavjud emas.")
        return

    file = FSInputFile(EXCEL_PATH, filename="Nova_Qabul_royxati.xlsx")
    await message.answer_document(
        file,
        caption="📊 Barcha ro'yxatdan o'tganlar ma'lumotlari.\n"
        "Sheetlar: \"Barchasi\", har bir sana va har bir sinf uchun alohida.",
    )
