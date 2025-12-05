import allure
from src.order_api import OrderAPI
from src.data import ExpectedResponses, ResponseMessages, TestData


@allure.epic("Stellar Burgers API")
@allure.feature("Создание заказа")
class TestOrderCreation:

    @allure.story("Создание заказа с авторизацией")
    @allure.title("Создание заказа авторизованным пользователем")
    def test_create_order_with_auth(self, registered_user):
        order_api = OrderAPI()
        _, _, _, access_token, _ = registered_user
        order_api.set_auth_token(access_token)

        with allure.step("Создать заказ с тестовыми ингредиентами"):
            response = order_api.create_order(TestData.TEST_INGREDIENT_IDS[:2])

        response_body = response.json()

        with allure.step("Проверить код ответа 200"):
            assert response.status_code == ExpectedResponses.SUCCESSFUL_ORDER_CREATION[0]

        with allure.step("Проверить успешность операции"):
            assert response_body["success"] is True

        with allure.step("Проверить наличие номера заказа"):
            assert "order" in response_body
            assert "number" in response_body["order"]
            assert isinstance(response_body["order"]["number"], int)

    @allure.story("Создание заказа без авторизации")
    @allure.title("Создание заказа без токена")
    def test_create_order_without_auth(self):
        order_api = OrderAPI()
        order_api.set_auth_token(None)

        with allure.step("Создать заказ без авторизации"):
            response = order_api.create_order(TestData.TEST_INGREDIENT_IDS[:2])

        response_body = response.json()

        with allure.step("Проверить код ответа 401"):
            assert response.status_code == ExpectedResponses.ORDER_WITHOUT_AUTH[0]

        with allure.step("Проверить сообщение об ошибке"):
            assert response_body == ResponseMessages.UNAUTHORIZED

    @allure.story("Создание заказа с ингредиентами")
    @allure.title("Создание заказа с одним ингредиентом")
    def test_create_order_with_one_ingredient(self, registered_user):
        order_api = OrderAPI()
        _, _, _, access_token, _ = registered_user
        order_api.set_auth_token(access_token)

        with allure.step("Создать заказ с одним ингредиентом"):
            response = order_api.create_order([TestData.TEST_INGREDIENT_IDS[0]])

        response_body = response.json()

        with allure.step("Проверить код ответа 200"):
            assert response.status_code == ExpectedResponses.SUCCESSFUL_ORDER_CREATION[0]

        with allure.step("Проверить успешность операции"):
            assert response_body["success"] is True

    @allure.story("Создание заказа без ингредиентов")
    @allure.title("Создание заказа с пустым списком ингредиентов")
    def test_create_order_without_ingredients(self, registered_user):
        order_api = OrderAPI()
        _, _, _, access_token, _ = registered_user
        order_api.set_auth_token(access_token)

        with allure.step("Создать заказ без ингредиентов"):
            response = order_api.create_order([])

        response_body = response.json()

        with allure.step("Проверить код ответа 400"):
            assert response.status_code == ExpectedResponses.ORDER_WITHOUT_INGREDIENTS[0]

        with allure.step("Проверить сообщение об ошибке"):
            assert response_body == ResponseMessages.INGREDIENTS_REQUIRED

    @allure.story("Создание заказа с неверным хешем ингредиентов")
    @allure.title("Создание заказа с невалидным ингредиентом")
    def test_create_order_with_invalid_ingredient(self, registered_user):
        order_api = OrderAPI()
        _, _, _, access_token, _ = registered_user
        order_api.set_auth_token(access_token)

        with allure.step("Создать заказ с невалидным ингредиентом"):
            response = order_api.create_order([TestData.INVALID_INGREDIENT_IDS[0]])

        with allure.step("Проверить код ответа 500"):
            assert response.status_code == ExpectedResponses.ORDER_INVALID_INGREDIENT[0]

    @allure.story("Создание заказа с ингредиентами")
    @allure.title("Создание заказа с несколькими ингредиентами")
    def test_create_order_with_multiple_ingredients(self, registered_user):
        order_api = OrderAPI()
        _, _, _, access_token, _ = registered_user
        order_api.set_auth_token(access_token)

        with allure.step("Создать заказ с несколькими ингредиентами"):
            response = order_api.create_order(TestData.TEST_INGREDIENT_IDS[:3])

        response_body = response.json()

        with allure.step("Проверить код ответа 200"):
            assert response.status_code == ExpectedResponses.SUCCESSFUL_ORDER_CREATION[0]

        with allure.step("Проверить успешность операции"):
            assert response_body["success"] is True