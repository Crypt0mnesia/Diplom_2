import allure
from src.user_api import UserAPI
from src.data import ExpectedResponses, ResponseMessages


@allure.epic("Stellar Burgers API")
@allure.feature("Логин пользователя")
class TestUserLogin:

    @allure.story("Вход под существующим пользователем")
    @allure.title("Успешная авторизация пользователя")
    def test_login_existing_user_success(self, registered_user):
        user_api = UserAPI()
        email, password, _, _, _ = registered_user

        with allure.step("Авторизовать пользователя"):
            response = user_api.login_user(email, password)

        response_body = response.json()

        with allure.step("Проверить код ответа 200"):
            assert response.status_code == ExpectedResponses.SUCCESSFUL_LOGIN[0]

        with allure.step("Проверить успешность операции"):
            assert response_body["success"] is True

        with allure.step("Проверить наличие токенов"):
            assert "accessToken" in response_body
            assert "refreshToken" in response_body

        with allure.step("Проверить наличие данных пользователя"):
            assert "user" in response_body
            assert response_body["user"]["email"] == email

    @allure.story("Вход с неверным логином и паролем")
    @allure.title("Авторизация с неверным email")
    def test_login_with_wrong_email_fails(self, registered_user):
        user_api = UserAPI()
        _, password, _, _, _ = registered_user

        with allure.step("Попытаться авторизоваться с неверным email"):
            response = user_api.login_user("wrong_email@test.com", password)

        response_body = response.json()

        with allure.step("Проверить код ответа 401"):
            assert response.status_code == ExpectedResponses.INVALID_LOGIN_CREDENTIALS[0]

        with allure.step("Проверить сообщение об ошибке"):
            assert response_body == ResponseMessages.INVALID_CREDENTIALS

    @allure.story("Вход с неверным логином и паролем")
    @allure.title("Авторизация с неверным паролем")
    def test_login_with_wrong_password_fails(self, registered_user):
        user_api = UserAPI()
        email, _, _, _, _ = registered_user

        with allure.step("Попытаться авторизоваться с неверным паролем"):
            response = user_api.login_user(email, "wrong_password")

        response_body = response.json()

        with allure.step("Проверить код ответа 401"):
            assert response.status_code == ExpectedResponses.INVALID_LOGIN_CREDENTIALS[0]

        with allure.step("Проверить сообщение об ошибке"):
            assert response_body == ResponseMessages.INVALID_CREDENTIALS

    @allure.story("Вход с неверным логином и паролем")
    @allure.title("Авторизация несуществующего пользователя")
    def test_login_nonexistent_user_fails(self, unregistered_user_data):
        user_api = UserAPI()
        email, password, _ = unregistered_user_data

        with allure.step("Попытаться авторизоваться несуществующего пользователя"):
            response = user_api.login_user(email, password)

        response_body = response.json()

        with allure.step("Проверить код ответа 401"):
            assert response.status_code == ExpectedResponses.INVALID_LOGIN_CREDENTIALS[0]

        with allure.step("Проверить сообщение об ошибке"):
            assert response_body == ResponseMessages.INVALID_CREDENTIALS