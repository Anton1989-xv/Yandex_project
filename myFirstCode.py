import requests

# Шаг 1: Отправить запрос на создание заказа
response = requests.post('https://0854530d-eb3a-4325-80cd-2bb61cde928e.serverhub.praktikum-services.ru/api/v1/orders', json={
    "firstName": "Naruto",
    "lastName": "Uchiha",
    "address": "Konoha, 142 apt.",
    "metroStation": 4,
    "phone": "+7 800 355 35 35",
    "rentTime": 5,
    "deliveryDate": "2020-06-06",
    "comment": "Saske, come back to Konoha",
    "color": [
        "BLACK"
    ]
})

# Проверить, что заказ создан успешно
response.raise_for_status()

# Шаг 2: Сохранить номер трека заказа
# Предполагаем, что трек возвращается в ответе
order_track = response.json()['track']

# Шаг 3: Отправить запрос на получение заказа по треку
get_response = requests.get(
    f'https://0854530d-eb3a-4325-80cd-2bb61cde928e.serverhub.praktikum-services.ru/api/v1/orders/track?t={order_track}')

# Шаг 4: Проверить, что код ответа равен 200
assert get_response.status_code == 200, "Код ответа не равен 200"

print("Тест прошел успешно!")
