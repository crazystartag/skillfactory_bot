import requests
import json


class APIException(Exception):
    pass


class CurrencyConverter:
    @staticmethod
    def get_price(base: str, quote: str, amount: float):
        """
        Получаем курсы валют, конвертируем валюту.
        :param base: запрашиваем цену валюты
        :param quote: получаем цену валюты
        :param amount: количество валюты
        :return: конвертированная сумма
        """
        # Доступные валюты
        currencies = ['EUR', 'USD', 'RUB']

        # Валидность валют
        if base.upper() not in currencies or quote.upper() not in currencies:
            raise APIException('Ошибка: одна из указанных валют неверна.')

        try:
            response = requests.get(
                f'https://api.exchangerate-api.com/v4/latest/{base}'
            )
            rates = json.loads(response.text)['rates']  # Получаем объект с котировками
            rate_quote = rates.get(quote.upper())

            if rate_quote is None:
                raise APIException('Ошибка: невозможно определить курс указанной валюты.')

            result = round(float(rate_quote) * float(amount), 2)
            return result
        except Exception as e:
            raise APIException(f'Ошибка при обработке запроса: {e}')