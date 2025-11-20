import telebot
import logging
from telebot.types import InlineKeyboardButton, InlineKeyboardMarkup

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# ВАЖНО: замените на ваш реальный токен
TOKEN = "8350826360:AAE-jHAQmSJTSAEP-v9Jm67Ph3WCrIeJeEY"

# Словарь категорий и ссылок (легко расширять)
CATEGORY_LINKS = {
    "shoes": "https://t.me/onlynormis/345",
    "tshirts": "https://t.me/onlynormis/345",
    "hats": "https://t.me/onlynormis/345",
    "cases": "https://t.me/onlynormis/345",
    "belts": "https://t.me/onlynormis/345",
    "stress_relief": "https://t.me/onlynormis/345"
}

# Тексты кнопок (отдельно для удобства изменений)
BUTTON_TEXT = {
    "shoes": "Обувь",
    "tshirts": "Футболки",
    "hats": "Шапки",
    "cases": "Чехлы",
    "belts": "Ремни",
    "stress_relief": "Антистрессы"
}

try:
    bot = telebot.TeleBot(TOKEN)
    logger.info("Бот успешно инициализирован")
except Exception as e:
    logger.critical(f"Ошибка при создании бота: {e}")
    exit(1)

@bot.message_handler(commands=['start'])
def start(message):
    """Обработчик команды /start — отправляет клавиатуру с категориями."""
    try:
        keyboard = InlineKeyboardMarkup(row_width=3)
        
        # Формируем кнопки по рядам
        row1 = [
            InlineKeyboardButton(BUTTON_TEXT["shoes"], url=CATEGORY_LINKS["shoes"]),
            InlineKeyboardButton(BUTTON_TEXT["tshirts"], url=CATEGORY_LINKS["tshirts"]),
            InlineKeyboardButton(BUTTON_TEXT["hats"], url=CATEGORY_LINKS["hats"])
        ]
        row2 = [
            InlineKeyboardButton(BUTTON_TEXT["cases"], url=CATEGORY_LINKS["cases"]),
            InlineKeyboardButton(BUTTON_TEXT["belts"], url=CATEGORY_LINKS["belts"]),
            InlineKeyboardButton(BUTTON_TEXT["stress_relief"], url=CATEGORY_LINKS["stress_relief"])
        ]
        
        keyboard.add(*row1, *row2)

        bot.send_message(
            chat_id=message.chat.id,
            text=(
                "🛒 Добро пожаловать в Salt Shop!\n\n"
                "Выберите категорию товара:\n"
                "Нажмите на кнопку — ссылка откроется в браузере."
            ),
            reply_markup=keyboard,
            parse_mode='Markdown'
        )
        logger.info(f"Клавиатура отправлена пользователю {message.chat.id}")

    except Exception as e:
        logger.error(f"Ошибка в /start: {e}")
        bot.send_message(message.chat.id, "Произошла ошибка. Попробуйте снова /start.")

@bot.message_handler(func=lambda msg: True)
def handle_all_messages(message):
    """Обрабатывает все текстовые сообщения (не /start)."""
    bot.send_message(
        message.chat.id,
        "Если хотите поговорить с ботом то лучше погроворить с главой SALT SHOP : @SigmaMomentss или @Godiayr"
    )

@bot.callback_query_handler(func=lambda call: True)
def handle_unknown_callbacks(call):
    """Ловит неизвестные callback (на всякий случай)."""
    logger.warning(f"Неизвестный callback: {call.data}")
    bot.answer_callback_query(call.id, "Эта кнопка больше не активна.")

def main():
    """Основная функция запуска бота."""
    # Проверка токена
    if len(TOKEN.split(":")) != 2 or not TOKEN.split(":")[1]:
        logger.critical("Некорректный токен! Проверьте формат: XXXXXXX:YYYYYYYYYY")
        return

    logger.info("Запуск бота...")
    try:
        bot.infinity_polling(
            timeout=30,
            long_polling_timeout=20,
            allowed_updates=['message', 'callback_query']
        )
    except Exception as e:
        logger.critical(f"Критическая ошибка при запуске: {e}")

if __name__ == "__main__":
    main()

    
