import allure
import data
from methods.offer_methods import OfferMethods


class TestCreateOffer:

    @allure.title("Успешное создание объявления в категории «Хобби»")
    @allure.description("Авторизованный пользователь создаёт объявление с изображением")
    def test_create_offer_success(self, authorized_user, offer_data, cleanup_offers):
        response = OfferMethods.create_offer(authorized_user["headers"], offer_data, image=data.TEST_IMAGE)
        response_body = response.json()
        cleanup_offers.append(response_body["id"])
        assert (response.status_code == 201 and
        response_body["name"] == offer_data["name"] and
        response_body["category"] == offer_data["category"] and
        response_body["condition"] == offer_data["condition"] and
        response_body["city"] == offer_data["city"] and
        response_body["description"] == offer_data["description"] and
        response_body["price"] == offer_data["price"] and
        response_body["owner"] == authorized_user["user"]["id"])
