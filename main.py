import telebot
# Замени 'TOKEN' на токен твоего бота
from config import TOKEN
from ai_logic import get_class
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я твой Telegram бот.")

@bot.message_handler(content_types=['photo'])
def get_class_on_photo(message):
    file_info = bot.get_file(message.photo[-1].file_id)
    file_name = file_info.file_path.split('/')[-1] 
    downloaded_file = bot.download_file(file_info.file_path)
    with open('images/'+file_name, 'wb') as new_file:
        new_file.write(downloaded_file)
    bot.send_message(message.chat.id, "Подождите идет определение")
    class_name, score = get_class('images/'+file_name)

    if class_name == "BMW" and score >= 0.90:
        bot.send_message(message.chat.id, "Это марка BMW")

    elif class_name == "Mercedes" and score >= 0.90:
        bot.send_message(message.chat.id, "Это марка Mercedes")

    elif class_name == "Haval" and score >= 0.90:
        bot.send_message(message.chat.id, "Это марка Haval")

    elif class_name == "Toyota" and score >= 0.90:
        bot.send_message(message.chat.id, "Это марка Toyota")

    else:
        bot.send_message(message.chat.id, "Этон не марка машины, не знаю что такое")



bot.polling()