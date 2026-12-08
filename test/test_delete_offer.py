import allure
from methods.offer_methods import OfferMethods
from messages import OFFER_DELETED


class TestDeleteOffer:

    @allure.title("Успешное удаление объявления его автором")
    @allure.description("Автор удаляет своё объявление, проверяем ответ и отсутствие объявления в профиле")
    def test_delete_offer_success(self, created_offer):
        owner = created_offer["user"]
        offer_id = created_offer["offer"]["id"]
        response = OfferMethods.delete_offer(offer_id, owner["headers"])
        own_offers = OfferMethods.get_own_offers(owner["headers"]).json()["offers"]
        offer_ids = [offer["id"] for offer in own_offers]
        assert response.status_code == 200 and response.json()["message"] == OFFER_DELETED and offer_id not in offer_ids
