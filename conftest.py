import pytest
import allure
from src.user_api import UserAPI
from src.order_api import OrderAPI
from src.data_generator import generate_user_data, get_ingredients_from_api


@pytest.fixture
def registered_user():
    """
    ФИКСТУРА: регистрация пользователя + получение токенов
    """
    user_api = UserAPI()
    user_data = generate_user_data()

    with allure.step("Зарегистрировать пользователя"):
        register_response = user_api.register_user(
            user_data["email"],
            user_data["password"],
            user_data["name"]
        )

    with allure.step("Авторизовать пользователя"):
        login_response = user_api.login_user(
            user_data["email"],
            user_data["password"]
        )

    access_token = user_api.auth_token
    refresh_token = login_response.json().get("refreshToken")

    yield user_data["email"], user_data["password"], user_data["name"], access_token, refresh_token

    with allure.step("Выйти из системы"):
        user_api.logout_user(refresh_token)


@pytest.fixture
def fresh_ingredients():
    """
    ФИКСТУРА: получение ингредиентов с API
    """
    order_api = OrderAPI()

    with allure.step("Получить ингредиенты с сервера"):
        ingredients_response = get_ingredients_from_api(order_api)

    yield ingredients_response


@pytest.fixture
def unregistered_user_data():
    """
    ФИКСТУРА: данные незарегистрированного пользователя
    """
    user_data = generate_user_data()
    yield user_data["email"], user_data["password"], user_data["name"]