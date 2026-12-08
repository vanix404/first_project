
import telebot
from telebot import types  # ИСПРАВЛЕНО: импортируем types для кнопок
from yandex_music import Client, client

TOKEN = '8721481446:AAFhYuFAuSGikySxZmb1nni-2tkbV0n1Jz0'
bot = telebot.TeleBot(TOKEN)


token_yandex = 'y0__wgBEJHXjMYGGN74BiD1_PvFGXt56rMF1QR4W4A2PV1PF94Eo5j6'
client_yandex = Client(token_yandex).init()

# Функция для получения чарта (вынесли отдельно, чтобы использовать и для команды, и для кнопки)
def get_yandex_chart():
    try:

        my_chart = client_yandex.chart()

        text_reply = "🎵 ТОП-20 ЯНДЕКС МУЗЫКИ:\n\n"
        for i, item in enumerate(my_chart.chart.tracks[:20], start=1):
            name = item.track.title
            artist = item.track.artists[0].name
            text_reply += f'{i}. {artist} — {name}\n'  # Добавили нумерацию от 1 до  10
        return text_reply
    except Exception as e:
        return "❌ Не удалось загрузить чарт Яндекс Музыки. Проверьте токен."

# 1. Обработка команды /start

@bot.message_handler(commands=['start'])
def buttons(message):

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)

    btn1 = types.KeyboardButton('❗О боте')

    btn2 = types.KeyboardButton('🧛‍♀️ Чарты ')

    btn3 = types.KeyboardButton('🎧 Поиск песни')

    markup.add(btn1,btn2,btn3)

    bot.send_message(message.chat.id, "Привет!, Выберите кнопку:",reply_markup=markup)


@bot.message_handler(func=lambda message: message.text == '❗О боте')
def info(message):

    text_reply = '🏴‍☠️Привет, я бот показывающий чарты яндекс музыки в реальном времени.🏴‍☠️'

    bot.send_message(message.chat.id,text_reply)


@bot.message_handler(func=lambda message: message.text == '🧛‍♀️ Чарты')
def send_chart_command(message):

    text_reply = get_yandex_chart()

    bot.send_message(message.chat.id, text_reply)


@bot.message_handler(func=lambda message: message.text == '🎧 Поиск песни')
def ask_track_name(message):
    # Бот просит написать название
    msg = bot.send_message(message.chat.id, "Введите название песни или исполнителя:")

    bot.register_next_step_handler(msg, search_track)

def search_track(message):
    user_text = message.text

    search = client_yandex.search(user_text)

    trackss = search.tracks.results

    best_tracks = trackss[0]

    name = best_tracks.title
    artist = best_tracks.artists[0].name

    bot.send_message(message.chat.id,f'❗Ты искал:   {name}---{artist}❗')

bot.infinity_polling()
