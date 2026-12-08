import allure
from methods.user_methods import UserMethods
from messages import EMAIL_ALREADY_USED


class TestRegistration:

    @allure.title("Успешная регистрация нового пользователя с уникальным email")
    @allure.description("Для каждого запуска генерируется уникальный email, проверяется код ответа и тело")
    def test_register_unique_email_success(self, user_data):
        response = UserMethods.register_user(user_data)
        response_body = response.json()
        assert (response.status_code == 201 and
        response_body["user"]["email"] == user_data["email"] and
        response_body["access_token"]["access_token"])

    @allure.title("Повторная регистрация пользователя с email, который уже есть в БД")
    @allure.description("Регистрируем пользователя и повторяем регистрацию с тем же email")
    def test_register_existing_email(self, registered_user, user_data):
        response = UserMethods.register_user(user_data)
        assert response.status_code == 400 and response.json()["message"] == EMAIL_ALREADY_USED
