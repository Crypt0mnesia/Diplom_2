import allure
from src.user_api import UserAPI
from src.data import ExpectedResponses, ResponseMessages
from src.data_generator import generate_user_data


@allure.epic("Stellar Burgers API")
@allure.feature("Создание пользователя")
class TestUserCreation:

    @allure.story("Создать уникального пользователя")
    @allure.title("Успешная регистрация пользователя")
    def test_create_unique_user_success(self):
        user_api = UserAPI()
        user_data = generate_user_data()

        with allure.step("Зарегистрировать пользователя"):
            response = user_api.register_user(
                user_data["email"],
                user_data["password"],
                user_data["name"]
            )

        response_body = response.json()

        with allure.step("Проверить код ответа 200"):
            assert response.status_code == ExpectedResponses.SUCCESSFUL_REGISTRATION[0]

        with allure.step("Проверить успешность операции"):
            assert response_body["success"] is True

        with allure.step("Проверить наличие токенов"):
            assert "accessToken" in response_body
            assert "refreshToken" in response_body

        with allure.step("Проверить наличие данных пользователя"):
            assert "user" in response_body
            assert response_body["user"]["email"] == user_data["email"]
            assert response_body["user"]["name"] == user_data["name"]

    @allure.story("Создать пользователя, который уже зарегистрирован")
    @allure.title("Регистрация существующего пользователя")
    def test_create_existing_user_fails(self, registered_user):
        user_api = UserAPI()
        email, password, name, _, _ = registered_user

        with allure.step("Попытаться зарегистрировать существующего пользователя"):
            response = user_api.register_user(email, password, name)

        response_body = response.json()

        with allure.step("Проверить код ответа 403"):
            assert response.status_code == ExpectedResponses.USER_ALREADY_EXISTS[0]

        with allure.step("Проверить сообщение об ошибке"):
            assert response_body == ResponseMessages.USER_EXISTS

    @allure.story("Создать пользователя без обязательных полей")
    @allure.title("Регистрация без email")
    def test_create_user_without_email_fails(self):
        user_api = UserAPI()
        user_data = generate_user_data()

        with allure.step("Зарегистрировать пользователя без email"):
            response = user_api.register_user("", user_data["password"], user_data["name"])

        response_body = response.json()

        with allure.step("Проверить код ответа 403"):
            assert response.status_code == ExpectedResponses.MISSING_REGISTRATION_FIELDS[0]

        with allure.step("Проверить сообщение об ошибке"):
            assert response_body == ResponseMessages.MISSING_FIELDS

    @allure.story("Создать пользователя без обязательных полей")
    @allure.title("Регистрация без пароля")
    def test_create_user_without_password_fails(self):
        user_api = UserAPI()
        user_data = generate_user_data()

        with allure.step("Зарегистрировать пользователя без пароля"):
            response = user_api.register_user(user_data["email"], "", user_data["name"])

        response_body = response.json()

        with allure.step("Проверить код ответа 403"):
            assert response.status_code == ExpectedResponses.MISSING_REGISTRATION_FIELDS[0]

        with allure.step("Проверить сообщение об ошибке"):
            assert response_body == ResponseMessages.MISSING_FIELDS

    @allure.story("Создать пользователя без обязательных полей")
    @allure.title("Регистрация без имени")
    def test_create_user_without_name_fails(self):
        user_api = UserAPI()
        user_data = generate_user_data()

        with allure.step("Зарегистрировать пользователя без имени"):
            response = user_api.register_user(user_data["email"], user_data["password"], "")

        response_body = response.json()

        with allure.step("Проверить код ответа 403"):
            assert response.status_code == ExpectedResponses.MISSING_REGISTRATION_FIELDS[0]

        with allure.step("Проверить сообщение об ошибке"):
            assert response_body == ResponseMessages.MISSING_FIELDS