import telebot
from config import TOKEN
from logic import gen_pass
from logic import flip_coin
from random import choice
from random import random
#from facts import fac
import os


bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=["start"])
def send_hello(message):
    bot.reply_to(message, "Привет! Я твой Telegram бот. Напиши что-нибудь!")


@bot.message_handler(commands=["hello"])
def send_hello(message):
    bot.reply_to(message, "Привет! Как дела?")


@bot.message_handler(commands=["bye"])
def send_bye(message):
    bot.reply_to(message, "Пока! Удачи!")


@bot.message_handler(commands=["password"])
def make_password(message):
    bot.send_message(message.chat.id, str(gen_pass(8)))


@bot.message_handler(commands=["coin"])
def send_coin(message):
    coin = flip_coin()
    bot.reply_to(message, f"Монетка выпала так: {coin}")


@bot.message_handler(commands=["num"])
def choice_num(message):
    num = random.randint(1, 100)
    bot.send_message(message.chat.id, f"{num}")


@bot.message_handler(commands=["mem"])
def send_mem(message):
    img = choice(os.listdir("images"))
    with open(f"images/{img}", "rb") as f:
        bot.send_photo(message.chat.id, f)


'''@bot.message_handlers(commands=("read"))
def read_file(message):
    try:
        # Fact = choice(os.listdir('facts'))
        with open("asd.txt", "rb", encoding="utf-8") as f:
            con = f.read()
        bot.send_message(message.chat.id, f"facts.txt:\n\n{con}")
    except Exception as e:
        bot.send_message(message.chat.id, f"facts.txt:\n{e}")


@bot.message_handler(commands=["sendfile"])
def send_file(message):
    try:
        with open("asd.txt", "rb") as file:
            bot.send_document(message.chat.id, file)
    except Exception as e:
        bot.send_message(message.chat.id, f"❌ Ошибка: {e}")


@bot.message_handler(commands=["list"])
def list_files(message):
    files = [f for f in os.listdir(".") if os.path.isfile(f) and f.endswith(".txt")]
    if files:
        file_list = "\n".join(files)
        bot.send_message(message.chat.id, f"📁 Текстовые файлы:\n{file_list}")
    else:
        bot.send_message(message.chat.id, "Текстовые файлы не найдены")'''


@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)


bot.polling()
