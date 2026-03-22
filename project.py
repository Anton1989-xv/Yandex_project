#Антон Куренной, 41-я кагорта - Финальный проект. Инженер по тестированию
import requests

# Шаг 1: Отправить запрос на создание заказа
response = requests.post('https://d85636bc-5ffb-460a-ad9b-304954eae83a.serverhub.praktikum-services.ru//api/v1/orders', json={
  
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
order_track = response.json()['track']  # Предполагаем, что трек возвращается в ответе

# Шаг 3: Отправить запрос на получение заказа по треку
get_response = requests.get(f'https://d85636bc-5ffb-460a-ad9b-304954eae83a.serverhub.praktikum-services.ru/v1/orders/track?t={order_track}')

# Шаг 4: Проверить, что код ответа равен 200
assert get_response.status_code == 200, "Код ответа не равен 200"

print("Тест прошел успешно!")
