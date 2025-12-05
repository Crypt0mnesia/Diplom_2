import allure
from src.base_api import BaseAPI
from src.endpoints import REGISTER, LOGIN, LOGOUT, USER_INFO, PASSWORD_RESET, PASSWORD_RESET_RESET, TOKEN_REFRESH


class UserAPI(BaseAPI):
    def __init__(self):
        super().__init__()
        self.refresh_token = None

    @allure.step("Зарегистрировать пользователя")
    def register_user(self, email, password, name):
        payload = {
            "email": email,
            "password": password,
            "name": name
        }
        response = self.post(REGISTER, payload)

        if response.status_code == 200 and response.json().get("success"):
            data = response.json()
            self.set_auth_token(data.get("accessToken"))
            self.refresh_token = data.get("refreshToken")

        return response

    @allure.step("Авторизовать пользователя")
    def login_user(self, email, password):
        payload = {
            "email": email,
            "password": password
        }
        response = self.post(LOGIN, payload)

        if response.status_code == 200 and response.json().get("success"):
            data = response.json()
            self.set_auth_token(data.get("accessToken"))
            self.refresh_token = data.get("refreshToken")

        return response

    @allure.step("Выйти из системы")
    def logout_user(self, refresh_token=None):
        if refresh_token is None:
            refresh_token = self.refresh_token

        payload = {"token": refresh_token}
        response = self.post(LOGOUT, payload)
        self.set_auth_token(None)
        self.refresh_token = None
        return response

    @allure.step("Запрос на сброс пароля")
    def request_password_reset(self, email):
        payload = {"email": email}
        return self.post(PASSWORD_RESET, payload)

    @allure.step("Сброс пароля с кодом")
    def reset_password(self, password, token):
        payload = {
            "password": password,
            "token": token
        }
        return self.post(PASSWORD_RESET_RESET, payload)

    @allure.step("Обновить токен")
    def refresh_access_token(self):
        payload = {"token": self.refresh_token}
        response = self.post(TOKEN_REFRESH, payload)

        if response.status_code == 200 and response.json().get("success"):
            data = response.json()
            self.set_auth_token(data.get("accessToken"))
            self.refresh_token = data.get("refreshToken")

        return response

    @allure.step("Получить информацию о пользователе")
    def get_user_info(self):
        return self.get(USER_INFO)

    @allure.step("Обновить информацию о пользователе")
    def update_user_info(self, email=None, password=None, name=None):
        payload = {}
        if email is not None:
            payload["email"] = email
        if password is not None:
            payload["password"] = password
        if name is not None:
            payload["name"] = name

        return self.patch(USER_INFO, payload)
