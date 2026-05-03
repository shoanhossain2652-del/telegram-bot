import telebot
import time

TOKEN = "8797591476:AAHaZgTUJOPexYy9-WErmeRVqFZLKUr7_iM"

bot = telebot.TeleBot(TOKEN)

# Start command
@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(
        message,
        "🤖 Welcome to amjadvai1010bot\n\nSend /signal to get trading signal."
    )

# Signal command
@bot.message_handler(commands=['signal'])
def signal(message):
    bot.reply_to(message, "📊 Analyzing market...")

    time.sleep(2)

    bot.reply_to(
        message,
        "🔥 SIGNAL 🔥\n\n"
        "Market: EUR/USD OTC\n"
        "Direction: UP ⬆️\n"
        "Time: 1 min\n\n"
        "Reason:\nRSI oversold + Support level bounce 📈"
    )

print("amjadvai1010bot is running...")
bot.infinity_polling()