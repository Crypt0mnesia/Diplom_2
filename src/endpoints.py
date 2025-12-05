BASE_URL = "https://stellarburgers.education-services.ru/api"

# Auth endpoints
REGISTER = f"{BASE_URL}/api/auth/register"
LOGIN = f"{BASE_URL}/api/auth/login"
LOGOUT = f"{BASE_URL}/api/auth/logout"
USER_INFO = f"{BASE_URL}/api/auth/user"
TOKEN_REFRESH = f"{BASE_URL}/api/auth/token"

# Order endpoints
ORDERS = f"{BASE_URL}/api/orders"
ORDERS_ALL = f"{BASE_URL}/api/orders/all"
INGREDIENTS = f"{BASE_URL}/api/ingredients"

# Password reset
PASSWORD_RESET = f"{BASE_URL}/password-reset"
PASSWORD_RESET_RESET = f"{BASE_URL}/api/password-reset/reset"