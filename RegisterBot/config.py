import os
from dotenv import load_dotenv

load_dotenv()

# BotFather'dan olingan bot tokeningizni shu yerga yozing (yoki .env faylga)
BOT_TOKEN = os.getenv("BOT_TOKEN", "SIZNING_BOT_TOKENINGIZ")

# Admin Telegram ID'lar (faqat shu foydalanuvchilar /data buyrug'idan foydalana oladi)
# Bir nechta admin bo'lsa, ID'larni vergul bilan ajratib yozing: 111111,222222,333333
# O'z ID'ingizni bilish uchun @userinfobot ga /start yozing
ADMIN_IDS = {
    int(admin_id.strip())
    for admin_id in os.getenv("ADMIN_IDS", "123456789").split(",")
    if admin_id.strip()
}

# Ma'lumotlar bazasi va excel fayl yo'llari
DB_PATH = os.path.join("data", "nova_school.db")
EXCEL_PATH = os.path.join("data", "Nova_Qabul_royxati.xlsx")
