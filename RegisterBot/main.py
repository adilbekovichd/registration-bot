import asyncio
import logging
import os

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.types import BotCommand, BotCommandScopeChat, BotCommandScopeDefault

from config import ADMIN_IDS, BOT_TOKEN, DB_PATH
from database import init_db
from handlers import admin, start

logging.basicConfig(level=logging.INFO)


async def set_bot_commands(bot: Bot) -> None:
    # Oddiy foydalanuvchilar uchun menyu
    await bot.set_my_commands(
        [BotCommand(command="start", description="Ro'yhatdan o'tish")],
        scope=BotCommandScopeDefault(),
    )

    # Adminlar uchun menyu (qo'shimcha /data buyrug'i bilan)
    admin_commands = [
        BotCommand(command="start", description="Ro'yhatdan o'tish"),
        BotCommand(command="data", description="Ro'yxatlar excel faylini olish"),
    ]
    for admin_id in ADMIN_IDS:
        try:
            await bot.set_my_commands(admin_commands, scope=BotCommandScopeChat(chat_id=admin_id))
        except Exception:
            # Admin hali botga /start yozmagan bo'lishi mumkin - shunda chat topilmaydi, jim o'tkazamiz
            pass


async def main() -> None:
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    await init_db()

    bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp = Dispatcher()

    dp.include_router(start.router)
    dp.include_router(admin.router)

    await bot.delete_webhook(drop_pending_updates=True)
    await set_bot_commands(bot)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())


if __name__ == "__main__":
    asyncio.run(main())
