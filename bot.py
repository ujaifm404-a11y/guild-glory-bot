import telebot

TOKEN = "YAHAN_APNA_BOT_TOKEN_DALO"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "🔥 Welcome to Guild Glory Bot!")

@bot.message_handler(func=lambda message: True)
def reply(message):
    bot.reply_to(message, "👑 Guild Glory Bot is Active!")

bot.infinity_polling()
