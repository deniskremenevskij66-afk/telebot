import telebot
import time
import random
from telebot import types

bot = telebot.TeleBot('8226774052:AAFX9-P4_I9e7T6RofhEPZlX0LCaiebCvr4')

tex = ['думаю...', 'вычисляю...', 'калькулирую...', 'расчитываю...']


@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(types.KeyboardButton("/start"))
    bot.send_message(message.chat.id, 'Привет! Этот бот вычисляет факториалы. Введи число (до 1494):',
                     reply_markup=markup)


@bot.message_handler(content_types=['text'])
def fac(message):
    if message.text == '/start':
        start(message)

    elif message.text.isdigit():
        num = int(message.text)
        if num <= 1494:
            fak = 1
            for i in range(1, num + 1):
                fak *= i

            bot.send_message(message.chat.id, random.choice(tex))
            time.sleep(1)

            if 10 ** 180 < fak < 10 ** 360:
                bot.send_message(message.chat.id, 'Ого, число получается большим!')
            elif 10 ** 360 < fak < 10 ** 720:
                bot.send_message(message.chat.id, 'Число получается ОГРОМНЫМ!')
            elif fak > 10 ** 720:
                bot.send_message(message.chat.id, 'Число получается ГИГАНТСКИМ!')

            bot.send_message(message.chat.id, str(fak))
        else:
            bot.send_message(message.chat.id, 'Прости, это число слишком большое!😢')

    elif message.text == '/stop':
        bot.send_message(message.chat.id, 'Бот приостановлен. Чтобы начать снова, нажми /start',
                         reply_markup=types.ReplyKeyboardRemove())

    else:
        bot.send_message(message.chat.id, 'Введено не число!😤')


bot.polling(none_stop=True)