from telebot import TeleBot
from extensions import CurrencyConverter, APIException
from config import TOKEN

bot = TeleBot(TOKEN)


@bot.message_handler(commands=['start', 'help'])
def start(message):
    text = ("Привет!\n\n"
            "Я помогу тебе узнать стоимость одной валюты относительно другой.\n"
            "Отправь мне сообщение формата:\n"
            "<валюта1> <валюта2> <сумма>\n"
            "Например: USD EUR 100\n"
            "/values — показать доступные валюты.")
    bot.reply_to(message, text)


@bot.message_handler(commands=['values'])
def values(message):
    available_currencies = ['EUR', 'USD', 'RUB']
    text = "Доступные валюты:\n" + '\n'.join(available_currencies)
    bot.reply_to(message, text)


@bot.message_handler(content_types=['text'])
def convert_currency(message):
    try:
        input_values = message.text.split()
        if len(input_values) != 3:
            raise APIException('Ошибка: некорректный формат ввода.')

        base, quote, amount = input_values
        converted_amount = CurrencyConverter.get_price(base, quote, amount)
        text = f'{amount} {base} = {converted_amount} {quote}'
        bot.send_message(message.chat.id, text)
    except APIException as e:
        bot.reply_to(message, f'Ошибка: {e}')
    except Exception as e:
        bot.reply_to(message, f'Что-то пошло не так... {e}')


if __name__ == '__main__':
    print("Бот начал работу...")
    bot.polling(none_stop=True)