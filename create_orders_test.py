# Импортируем модуль sender_stand_request, содержащий функции для отправки HTTP-запросов к API.
import sender_stand_request

# Импортируем модуль data, в котором определены данные, необходимые для HTTP-запросов.
import data

# эта функция меняет значения в параметре firstName


def test_get_new_order(track_id):
    # копирование словаря с телом запроса из файла data, чтобы не потерять данные в исходном словаре
    current_body = data.orders_body.copy()
    # создаем новый заказ
    new_order_response = sender_stand_request.post_new_order(current_body)
    # Получите трек-номер заказа из ответа
    order_track = new_order_response.json()['track']
    # Выполняем запрос на получение заказа по треку
    order_details = sender_stand_request.get_order_by_track(order_track)
    assert order_details.status_code == 201
