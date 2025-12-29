import os
import psycopg2
from openai import OpenAI
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters
from scraper import scrape_booktech

# 1. SOZLAMALAR - Environment variables dan olish
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_TOKEN")

client = OpenAI(api_key=OPENAI_API_KEY)

# 2. BAZA SOZLAMALARI - Railway PostgreSQL uchun
DATABASE_URL = os.getenv("DATABASE_URL")


def get_db_connection():
    """Railway PostgreSQL ulanishi"""
    if DATABASE_URL:
        return psycopg2.connect(DATABASE_URL)
    return None


def init_db():
    try:
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS users (
                    user_id BIGINT PRIMARY KEY,
                    username TEXT,
                    first_name TEXT,
                    last_interaction TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            conn.commit()
            cursor.close()
            conn.close()
            print("✅ Baza tayyor!")
    except Exception as e:
        print(f"Baza xatosi (init): {e}. Bot bazasiz ishlamoqda...")


def save_user(user_id, username, first_name):
    try:
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO users (user_id, username, first_name, last_interaction)
                VALUES (%s, %s, %s, CURRENT_TIMESTAMP)
                ON CONFLICT (user_id) DO UPDATE 
                SET last_interaction = EXCLUDED.last_interaction;
            ''', (user_id, username, first_name))
            conn.commit()
            cursor.close()
            conn.close()
    except Exception as e:
        print(f"Ma'lumot saqlashda xato: {e}")


# 3. CHAT LOGIKASI
async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    user_text = update.message.text

    # Bazaga saqlash (xato bo'lsa ham bot ishlayveradi)
    save_user(user.id, user.username, user.first_name)

    # Saytdan ma'lumotlarni olish
    fresh_data = scrape_booktech()

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": f"Siz BookTech.uz yordamchisisiz. Sayt ma'lumotlari: {fresh_data}"
                },
                {"role": "user", "content": user_text}
            ],
            temperature=0.7
        )
        await update.message.reply_text(response.choices[0].message.content)
    except Exception as e:
        print(f"GPT xatosi: {e}")
        await update.message.reply_text("Kechirasiz, hozir javob bera olmayman.")


# 4. ISHGA TUSHIRISH
if __name__ == '__main__':
    # Bazani yaratishga urinish
    init_db()

    # Botni qurish
    app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()

    print("🟢 BookTech.Uz boti ishga tushdi!")

    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), chat))

    # Railway uchun polling
    app.run_polling(drop_pending_updates=True)
