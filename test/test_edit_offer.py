import allure
import data
from methods.offer_methods import OfferMethods
from messages import EDIT_FOREIGN_OFFER_FORBIDDEN


class TestEditOffer:

    @allure.title("Успешное редактирование полей объявления его автором")
    @allure.description("Автор изменяет название и стоимость своего объявления")
    def test_edit_offer_fields_success(self, created_offer):
        owner = created_offer["user"]
        edited_data = {
            "name": data.UPDATED_OFFER_NAME,
            "category": created_offer["offer_data"]["category"],
            "condition": created_offer["offer_data"]["condition"],
            "city": created_offer["offer_data"]["city"],
            "description": created_offer["offer_data"]["description"],
            "price": data.UPDATED_OFFER_PRICE,
        }
        response = OfferMethods.edit_offer(created_offer["offer"]["id"], owner["headers"], edited_data)
        response_body = response.json()
        assert (response.status_code == 200 and
        response_body["id"] == created_offer["offer"]["id"] and
        response_body["name"] == data.UPDATED_OFFER_NAME and
        response_body["price"] == data.UPDATED_OFFER_PRICE)

    @allure.title("Редактирование объявления другим пользователем")
    @allure.description("Объявление создано одним пользователем, редактируется под токеном другого")
    def test_edit_offer_of_another_user(self, created_offer, another_authorized_user):
        edited_data = {
            "name": data.UPDATED_OFFER_NAME,
            "category": created_offer["offer_data"]["category"],
            "condition": created_offer["offer_data"]["condition"],
            "city": created_offer["offer_data"]["city"],
            "description": created_offer["offer_data"]["description"],
            "price": data.UPDATED_OFFER_PRICE,
        }
        response = OfferMethods.edit_offer(
            created_offer["offer"]["id"], another_authorized_user["headers"], edited_data
        )
        assert response.status_code == 401 and response.json()["message"] == EDIT_FOREIGN_OFFER_FORBIDDEN
