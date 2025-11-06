
import telebot

bot=telebot.TeleBot("telegram_token")

@bot.message_handler(content_types=['text'])
 
def message_received(message):
    bot.send_message(chat_id=message.from_user.id, text=message.text)

bot.polling(True)