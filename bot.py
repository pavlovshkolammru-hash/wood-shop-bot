import telebot

TOKEN = "8897057684:AAE-K81ttuVLwHKeTXwPyKLDMxJ0-efmF_Q"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(
        message,
        "Привет! Я бот магазина. Чем могу помочь?\n\n"
        "Напиши:\n"
        "/catalog — покажу каталог товаров\n"
        "/help — список команд"
    )

@bot.message_handler(commands=['catalog'])
def show_catalog(message):
    catalog_text = (
        "🪵 Каталог товаров:\n\n"
        "1. Доска обрезная — от 12 000 ₽/м³\n"
        "2. Брусок строганый — от 18 000 ₽/м³\n"
        "3. Вагонка — от 21 000 ₽/м³\n\n"
        "Хочешь конкретный товар? Напиши его название — подскажу цену и наличие."
    )
    bot.send_message(message.chat.id, catalog_text)

@bot.message_handler(commands=['help'])
def show_help(message):
    bot.reply_to(message, "Доступные команды: /start, /catalog, /help")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(
        message,
        "Я пока учусь, но понял: ты спрашиваешь про товар. "
        "Для быстрого ответа используй /catalog или напиши название — я помогу."
    )

print("Бот запущен...")
bot.polling(none_stop=True)
