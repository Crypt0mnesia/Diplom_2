import allure
from src.base_api import BaseAPI
from src.endpoints import ORDERS, ORDERS_ALL, INGREDIENTS


class OrderAPI(BaseAPI):
    @allure.step("Создать заказ")
    def create_order(self, ingredients):
        payload = {"ingredients": ingredients}
        return self.post(ORDERS, payload)

    @allure.step("Получить список всех заказов")
    def get_all_orders(self):
        return self.get(ORDERS_ALL)

    @allure.step("Получить заказы пользователя")
    def get_user_orders(self):
        return self.get(ORDERS)

    @allure.step("Получить список ингредиентов")
    def get_ingredients(self):
        return self.get(INGREDIENTS)