import telebot
import os    
    # Инициализация бота с использованием его токена
bot = telebot.TeleBot("token")

    # Обработчик команды '/start' и '/hello'
@bot.message_handler(commands=['start', 'hello'])
def send_welcome(message):
    bot.reply_to(message, f'Привет! Меня зовут Экобот, и я расскажу тебе о том, что ты должен сделать для того, чтобы все обитатели вашей планеты в скором времени НЕ УТОНУЛИ В  МУСОРЕ. О, извини. Начнем!')
    bot.reply_to(message, f'Мои команды: /go ; /again ; /again_again ')
    
@bot.message_handler(commands=['go'])
def send_go(message):
    bot.reply_to(message, f'Мой друг, я, правда, не ожидал, что зайдешь настолько далеко! Что ж, у меня для тебя есть много интересного! Например: ')
    with open('Eco/eco1.png', 'rb') as f:  
        bot.send_photo(message.chat.id, f)  
@bot.message_handler(commands=['again'])
def send_go(message):
    bot.reply_to(message, f'Мой друг, я, правда, не ожидал, что зайдешь настолько далеко! Что ж, у меня для тебя есть много интересного! Например: ')
    with open('Eco/eco2.png', 'rb') as f:  
        bot.send_photo(message.chat.id, f)
@bot.message_handler(commands=['again_again'])
def send_go(message):
    bot.reply_to(message, f'Мой друг, я, правда, не ожидал, что зайдешь настолько далеко! Что ж, у меня для тебя есть много интересного! Например: ')
    with open('Eco/eco3.png', 'rb') as f:  
        bot.send_photo(message.chat.id, f)    

bot.polling()