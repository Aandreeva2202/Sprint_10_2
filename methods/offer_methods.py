import allure
import requests
from requests_toolbelt.multipart.encoder import MultipartEncoder
from urls import CREATE_OFFER_URL, LISTINGS_URL, OWN_OFFERS_URL, UPDATE_OFFER_URL


class OfferMethods:

    @staticmethod
    def build_multipart_fields(offer_data, image=None):
        # готовит поля объявления для multipart/form-data
        # MultipartEncoder принимает только строковые значения,
        # поэтому каждое скалярное поле приводится к строке
        fields = {
            "name": str(offer_data["name"]),
            "category": str(offer_data["category"]),
            "condition": str(offer_data["condition"]),
            "city": str(offer_data["city"]),
            "description": str(offer_data["description"]),
            "price": str(offer_data["price"]),
        }
        if image is not None:
            fields["images"] = image
        return fields

    @staticmethod
    @allure.step("Создание объявления")
    def create_offer(headers, offer_data, image):
        # создаёт объявление, тело запроса передаётся в формате multipart/form-data
        encoder = MultipartEncoder(fields=OfferMethods.build_multipart_fields(offer_data, image))
        return requests.post(
            CREATE_OFFER_URL,
            data=encoder,
            headers={"Content-Type": encoder.content_type, **headers},
            verify=False,
        )

    @staticmethod
    @allure.step("Редактирование объявления")
    def edit_offer(offer_id, headers, offer_data):
        # редактирует объявление, тело запроса передаётся в формате multipart/form-data
        encoder = MultipartEncoder(fields=OfferMethods.build_multipart_fields(offer_data))
        return requests.patch(
            f"{UPDATE_OFFER_URL}/{offer_id}",
            data=encoder,
            headers={"Content-Type": encoder.content_type, **headers},
            verify=False,
        )

    @staticmethod
    @allure.step("Удаление объявления")
    def delete_offer(offer_id, headers):
        return requests.delete(f"{LISTINGS_URL}/{offer_id}", headers=headers, verify=False)

    @staticmethod
    @allure.step("Получение списка объявлений пользователя")
    def get_own_offers(headers):
        return requests.get(OWN_OFFERS_URL, headers=headers, verify=False)
