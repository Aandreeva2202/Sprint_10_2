import pytest
import data
from methods.offer_methods import OfferMethods
from methods.user_methods import UserMethods


@pytest.fixture(scope="function")
def user_data():
    # уникальные данные для регистрации нового пользователя
    return UserMethods.generate_user_data()


@pytest.fixture(scope="function")
def registered_user(user_data):
    # предусловие: пользователь зарегистрирован, известен его токен
    response = UserMethods.register_user(user_data)
    token = response.json()["access_token"]["access_token"]
    yield {
        "email": user_data["email"],
        "password": user_data["password"],
        "user": response.json()["user"],
        "token": token,
        "headers": {"Authorization": f"Bearer {token}"},
    }


@pytest.fixture(scope="function")
def authorized_user(registered_user):
    # предусловие: пользователь зарегистрирован и авторизован
    response = UserMethods.login_user({
        "email": registered_user["email"],
        "password": registered_user["password"],
    })
    token = response.json()["token"]["access_token"]
    return {
        "email": registered_user["email"],
        "password": registered_user["password"],
        "user": response.json()["user"],
        "token": token,
        "headers": {"Authorization": f"Bearer {token}"},
    }


@pytest.fixture(scope="function")
def another_authorized_user():
    # предусловие: второй (чужой) авторизованный пользователь
    new_user = UserMethods.generate_user_data()
    UserMethods.register_user(new_user)
    response = UserMethods.login_user({
        "email": new_user["email"],
        "password": new_user["password"],
    })
    token = response.json()["token"]["access_token"]
    return {
        "email": new_user["email"],
        "headers": {"Authorization": f"Bearer {token}"},
    }


@pytest.fixture(scope="function")
def offer_data():
    # данные нового объявления
    return {
        "name": data.OFFER_NAME,
        "category": data.OFFER_CATEGORY,
        "condition": data.OFFER_CONDITION,
        "city": data.OFFER_CITY,
        "description": data.OFFER_DESCRIPTION,
        "price": data.OFFER_PRICE,
    }


@pytest.fixture(scope="function")
def created_offer(authorized_user, offer_data):
    # предусловие: у авторизованного пользователя есть объявление
    # после теста объявление удаляется
    response = OfferMethods.create_offer(authorized_user["headers"], offer_data, image=data.TEST_IMAGE)
    yield {
        "offer": response.json(),
        "offer_data": offer_data,
        "user": authorized_user,
    }
    OfferMethods.delete_offer(response.json()["id"], authorized_user["headers"])


@pytest.fixture(scope="function")
def cleanup_offers(authorized_user):
    # очистка после теста: удаляет все объявления, созданные в его рамках
    offer_ids = []
    yield offer_ids
    for offer_id in offer_ids:
        OfferMethods.delete_offer(offer_id, authorized_user["headers"])
