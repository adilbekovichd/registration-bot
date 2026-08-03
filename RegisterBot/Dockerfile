FROM python:3.11-slim

# Python konsolga darhol log chiqarishi uchun
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

WORKDIR /app

# Avval faqat requirements.txt ni ko'chiramiz - shunda kod o'zgarganda
# dependency layer qayta build bo'lmaydi (docker cache samaradorligi)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Qolgan barcha loyiha fayllarini ko'chiramiz
COPY . .

# Baza va excel fayllar shu papkada saqlanadi (volume orqali tashqariga chiqariladi)
RUN mkdir -p /app/data

CMD ["python", "main.py"]
