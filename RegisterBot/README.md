# Nova International AI School — Qabul boti

Aiogram 3 asosida yozilgan, o'quvchilarni ro'yxatdan o'tkazuvchi Telegram bot.

## Imkoniyatlari

- `/start` bosilganda xush kelibsiz xabari va ro'yxatdan o'tish jarayoni boshlanadi
- Bosqichlar:
  1. Telefon raqamini yuborish (Telegram "kontakt" tugmasi orqali, avtomatik)
  2. Ism
  3. Familiya
  4. Sinf (1-sinfdan 8-sinfgacha, inline tugmalar)
  5. Yashash manzili (Tuman, Shahar)
- Bot menyusi (chap pastdagi "Menu" tugmasi) avtomatik sozlanadi:
  - Oddiy foydalanuvchilar: `/start` — Ro'yhatdan o'tish
  - Adminlar: `/start` va `/data` ikkalasi ham ko'rinadi
- Barcha ma'lumotlar **SQLite** bazasida saqlanadi (`data/nova_school.db`)
- Har bir ro'yxatdan o'tish bitta umumiy **Excel** faylga (`data/Nova_Qabul_royxati.xlsx`) yoziladi:
  - `Barchasi` — barcha ro'yxatdan o'tganlar
  - Har bir kun uchun alohida sheet (masalan `01.08.2026`)
  - Har bir sinf uchun alohida sheet (masalan `3-sinf`)
- `/data` buyrug'i — **faqat adminlar** uchun (bir nechta admin bo'lishi mumkin), Excel faylni to'liq holda yuboradi

## O'rnatish

1. Python 3.11+ o'rnatilgan bo'lishi kerak.
2. Kerakli kutubxonalarni o'rnating:

```bash
pip install -r requirements.txt
```

3. `.env.example` faylidan nusxa olib `.env` deb nomlang va to'ldiring:

```bash
cp .env.example .env
```

```
BOT_TOKEN=SIZNING_BOTFATHERDAN_OLGAN_TOKENINGIZ
# Bir nechta admin bo'lsa, ID'larni vergul bilan ajratib yozing
ADMIN_IDS=111111111,222222222,333333333
```

- Bot tokenini **@BotFather** orqali oling.
- O'z Telegram ID'ingizni bilish uchun **@userinfobot** ga `/start` yozing.

4. Botni ishga tushiring:

```bash
python main.py
```

## Docker orqali serverga deploy qilish (tavsiya etiladi)

Server (VPS)da Docker va Docker Compose o'rnatilgan bo'lishi kerak.

1. Loyihani serverga yuklang (masalan `scp`, `git clone` yoki zip orqali).
2. `.env` faylini yarating va to'ldiring (yuqoridagi 3-qadamdagidek):

```bash
cp .env.example .env
nano .env
```

3. Botni build qilib, fon rejimida ishga tushiring:

```bash
docker compose up -d --build
```

4. Loglarni kuzatish:

```bash
docker compose logs -f
```

5. Botni to'xtatish / qayta ishga tushirish:

```bash
docker compose down
docker compose restart
```

6. Kodni yangilagandan keyin qayta deploy qilish:

```bash
git pull   # yoki yangi fayllarni yuklang
docker compose up -d --build
```

**Muhim:** `docker-compose.yml`dagi `./data:/app/data` volume tufayli SQLite baza
(`nova_school.db`) va Excel fayl (`Nova_Qabul_royxati.xlsx`) konteyner ichida
emas, serverning `data/` papkasida saqlanadi — konteyner o'chirilsa yoki qayta
build qilinsa ham ma'lumotlar yo'qolmaydi.

## Papka tuzilishi

```
nova_qabul_bot/
├── main.py              # botni ishga tushiruvchi asosiy fayl
├── config.py             # token, admin ID, fayl yo'llari
├── database.py            # SQLite bilan ishlash
├── excel_utils.py          # Excel faylga yozish
├── states.py               # FSM holatlari (ro'yxatdan o'tish bosqichlari)
├── keyboards.py             # tugmalar (kontakt, sinf tanlash)
├── handlers/
│   ├── start.py               # ro'yxatdan o'tish jarayoni
│   └── admin.py                # /data buyrug'i
├── data/                        # baza va excel fayl shu yerda saqlanadi
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── requirements.txt
└── .env.example
```

## Eslatmalar

- `data/` papkasi avtomatik yaratiladi, hech narsa qilish shart emas.
- Docker ishlatmasangiz, botni doim ishlab turishi uchun uni VPS'da `systemd`,
  `screen`, `tmux` yoki `pm2`/`supervisor` kabi vositalar bilan fon rejimida
  ishga tushirish tavsiya etiladi.
- Agar ro'yxatdan o'tishlar juda ko'p bo'lsa va bitta Excel fayl og'irlashib
  ketsa, kerak bo'lganda `excel_utils.py` faylidagi mantiqni oyma-oy alohida
  fayllarga bo'lib saqlaydigan qilib o'zgartirish mumkin.
