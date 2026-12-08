import random
import string

import allure
import requests
from urls import SIGNIN_URL, SIGNUP_URL


class UserMethods:

    @staticmethod
    @allure.step("Генерация данных пользователя")
    def generate_user_data():
        # метод генерирует строку, состоящую только из букв нижнего регистра, в качестве параметра передаём длину строки
        def generate_random_string(length):
            letters = string.ascii_lowercase
            random_string = ''.join(random.choice(letters) for i in range(length))
            return random_string

        # генерируем email, пароль и имя пользователя
        email = f"test_{generate_random_string(5)}@test.com"
        password = generate_random_string(10)
        name = generate_random_string(10)

        # собираем словарь
        payload = {
            "email": email,
            "password": password,
            "submitPassword": password,
            "name": name
        }

        # возвращаем словарь
        return payload

    @staticmethod
    @allure.step("Регистрация пользователя")
    def register_user(user_data):
        return requests.post(SIGNUP_URL, json=user_data, verify=False)

    @staticmethod
    @allure.step("Авторизация пользователя")
    def login_user(credentials):
        return requests.post(SIGNIN_URL, json=credentials, verify=False)
