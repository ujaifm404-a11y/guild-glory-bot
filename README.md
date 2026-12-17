# guild-glory-bot
Guild gelory bot 

import os
import telebot

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Welcome to Guild Gelory Bot! 🎮")

@bot.message_handler(func=lambda message: True)
def reply(message):
    bot.reply_to(message, "Guild Gelory Bot is Active! 🔥")

bot.infinity_polling()

pyTelegramBotAPI
