# Создадим запрос на создание заказа

# Импорт необходимых модулей и данных для запроса
import requests
import data
import configuration


# Определение функции post_new_user для отправки POST-запроса на создание нового заказа
def post_new_order(orders_body):
    # Выполнение POST-запроса с использованием URL из конфигурационного файла, тела запроса и заголовков
    # URL_SERVICE и USER_PATH объединяются для формирования полного URL для запроса
    # json=user_body используется для отправки данных пользователя в формате JSON
    # headers=data.headers устанавливает заголовки запроса из модуля data
    return requests.post(configuration.BASE_API_URL + configuration.ORDERS_PATH,
                         json=orders_body, headers=data.headers)


def get_order_by_track(track_number):
    # Формирование URL для запроса
    url = configuration.BASE_API_URL + \
        configuration.ORDERS_PATH + "/track?t=" + str(track_number)

    # Выполнение GET-запроса
    return requests.get(url, headers=data.headers)

