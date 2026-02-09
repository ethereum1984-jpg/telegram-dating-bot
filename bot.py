import telebot
from telebot import types
import sqlite3
from datetime import datetime
import os

TOKEN = os.getenv("TOKEN")
bot = telebot.TeleBot(TOKEN)

# --- База данных ---
conn = sqlite3.connect("dating.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY,
    gender TEXT,
    age INTEGER,
    latitude REAL,
    longitude REAL,
    bio TEXT,
    photo TEXT,
    search_gender TEXT,
    min_age INTEGER,
    max_age INTEGER,
    radius INTEGER DEFAULT 50,
    last_active TEXT,
    is_premium INTEGER DEFAULT 0,
    daily_likes INTEGER DEFAULT 0,
    vip INTEGER DEFAULT 0,
    last_post_date TEXT,
    referrals_today INTEGER DEFAULT 0
)
""")
conn.commit()

# --- Минимальный шаблон функций ---
@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id
    bot.send_message(message.chat.id,
        "Привет! Бот знакомств запущен.\nПервая публикация бесплатная, вторая через реферальную систему или Premium.")

# --- Пример меню и публикаций ---
def main_menu(chat_id):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(types.KeyboardButton("🔍 Смотреть анкеты"))
    markup.add(types.KeyboardButton("👤 Моя анкета"))
    markup.add(types.KeyboardButton("✏️ Изменить анкету"))
    markup.add(types.KeyboardButton("📍 Обновить геолокацию"))
    markup.add(types.KeyboardButton("⚙ Настройки"))
    bot.send_message(chat_id, "Главное меню:", reply_markup=markup)

bot.infinity_polling()
