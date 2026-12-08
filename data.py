import base64

# Данные создаваемого объявления
OFFER_NAME = "Горный велосипед"
OFFER_CATEGORY = "Хобби"
OFFER_CONDITION = "Б/У"
OFFER_CITY = "Москва"
OFFER_DESCRIPTION = "Объявление, созданное автотестом"
OFFER_PRICE = 1000

# Данные для редактирования объявления
UPDATED_OFFER_NAME = "Электровелосипед"
UPDATED_OFFER_PRICE = 2500

# Справочники сервиса «Доска»
CATEGORIES = ["Авто", "Книги", "Садоводство", "Хобби", "Технологии"]
CITIES = ["Москва", "Санкт-Петербург", "Новосибирск", "Екатеринбург", "Нижний Новгород", "Казань"]
CONDITIONS = ["Новый", "Б/У"]

# Тестовое изображение (PNG 1x1) для загрузки в объявление: (имя файла, содержимое, mime-тип)
_PNG_1X1_BASE64 = (
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJ"
    "AAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg=="
)
TEST_IMAGE = ("test_image.png", base64.b64decode(_PNG_1X1_BASE64), "image/png")
