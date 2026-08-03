import aiosqlite
from datetime import datetime
from pytz import timezone

from config import DB_PATH


async def init_db() -> None:
    """Ma'lumotlar bazasi va jadvalni yaratadi (agar mavjud bo'lmasa)."""
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            """
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                telegram_id INTEGER NOT NULL,
                phone TEXT NOT NULL,
                ism TEXT NOT NULL,
                familiya TEXT NOT NULL,
                sinf TEXT NOT NULL,
                manzil TEXT NOT NULL,
                reg_date TEXT NOT NULL,
                reg_time TEXT NOT NULL
            )
            """
        )
        await db.commit()


async def add_student(
    telegram_id: int,
    phone: str,
    ism: str,
    familiya: str,
    sinf: str,
    manzil: str,
) -> tuple[str, str]:
    """Yangi ro'yxatdan o'tishni bazaga yozadi va (sana, vaqt)ni qaytaradi."""
    now = datetime.now(timezone("Asia/Tashkent"))
    reg_date = now.strftime("%d.%m.%Y")
    reg_time = now.strftime("%H:%M:%S")

    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            """
            INSERT INTO students (telegram_id, phone, ism, familiya, sinf, manzil, reg_date, reg_time)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (telegram_id, phone, ism, familiya, sinf, manzil, reg_date, reg_time),
        )
        await db.commit()

    return reg_date, reg_time


async def get_all_students() -> list[aiosqlite.Row]:
    """Barcha ro'yxatdan o'tganlar ro'yxatini qaytaradi."""
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute("SELECT * FROM students ORDER BY id")
        rows = await cursor.fetchall()
        return rows
