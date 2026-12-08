import allure
from methods.user_methods import UserMethods


class TestAuthorization:

    @allure.title("Успешная авторизация ранее зарегистрированного пользователя")
    @allure.description("Пользователь зарегистрирован фикстурой, проверяем вход с его учётными данными")
    def test_login_registered_user_success(self, registered_user):
        credentials = {
            "email": registered_user["email"],
            "password": registered_user["password"],
        }
        response = UserMethods.login_user(credentials)
        response_body = response.json()
        assert response.status_code == 201 and response_body["user"]["email"] == registered_user["email"] and response_body["token"]["access_token"]
