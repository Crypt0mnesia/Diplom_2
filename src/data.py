class StatusCodes:
    SUCCESS = 200
    CREATED = 201
    BAD_REQUEST = 400
    UNAUTHORIZED = 401
    FORBIDDEN = 403
    NOT_FOUND = 404
    CONFLICT = 409
    INTERNAL_SERVER_ERROR = 500


class ResponseMessages:
    USER_EXISTS = {"success": False, "message": "User already exists"}
    MISSING_FIELDS = {"success": False, "message": "Email, password and name are required fields"}
    INVALID_CREDENTIALS = {"success": False, "message": "email or password are incorrect"}
    UNAUTHORIZED = {"success": False, "message": "You should be authorised"}
    INGREDIENTS_REQUIRED = {"success": False, "message": "Ingredient ids must be provided"}
    RESET_EMAIL_SENT = {"success": True, "message": "Reset email sent"}
    PASSWORD_RESET_SUCCESS = {"success": True, "message": "Password successfully reset"}
    LOGOUT_SUCCESS = {"success": True, "message": "Successful logout"}
    EMAIL_ALREADY_EXISTS = {"success": False, "message": "User with such email already exists"}


class ExpectedResponses:
    SUCCESSFUL_REGISTRATION = (StatusCodes.SUCCESS, None)
    USER_ALREADY_EXISTS = (StatusCodes.FORBIDDEN, ResponseMessages.USER_EXISTS)
    MISSING_REGISTRATION_FIELDS = (StatusCodes.FORBIDDEN, ResponseMessages.MISSING_FIELDS)
    SUCCESSFUL_LOGIN = (StatusCodes.SUCCESS, None)
    INVALID_LOGIN_CREDENTIALS = (StatusCodes.UNAUTHORIZED, ResponseMessages.INVALID_CREDENTIALS)
    SUCCESSFUL_ORDER_CREATION = (StatusCodes.SUCCESS, None)
    ORDER_WITHOUT_AUTH = (StatusCodes.UNAUTHORIZED, ResponseMessages.UNAUTHORIZED)
    ORDER_WITHOUT_INGREDIENTS = (StatusCodes.BAD_REQUEST, ResponseMessages.INGREDIENTS_REQUIRED)
    ORDER_INVALID_INGREDIENT = (StatusCodes.INTERNAL_SERVER_ERROR, None)
    SUCCESSFUL_USER_INFO = (StatusCodes.SUCCESS, None)
    USER_INFO_WITHOUT_AUTH = (StatusCodes.UNAUTHORIZED, ResponseMessages.UNAUTHORIZED)
    PASSWORD_RESET_REQUEST_SENT = (StatusCodes.SUCCESS, ResponseMessages.RESET_EMAIL_SENT)
    PASSWORD_RESET_SUCCESS = (StatusCodes.SUCCESS, ResponseMessages.PASSWORD_RESET_SUCCESS)
    LOGOUT_SUCCESS = (StatusCodes.SUCCESS, ResponseMessages.LOGOUT_SUCCESS)
    SUCCESSFUL_USER_UPDATE = (StatusCodes.SUCCESS, None)
    USER_UPDATE_EMAIL_CONFLICT = (StatusCodes.FORBIDDEN, ResponseMessages.EMAIL_ALREADY_EXISTS)
    USER_UPDATE_UNAUTHORIZED = (StatusCodes.UNAUTHORIZED, ResponseMessages.UNAUTHORIZED)


class TestData:
    TEST_INGREDIENT_IDS = [
        "60d3b41abdacab0026a733c6",
        "60d3b41abdacab0026a733c7",
        "60d3b41abdacab0026a733c8",
        "60d3b41abdacab0026a733c9",
    ]

    INVALID_INGREDIENT_IDS = [
        "invalid_hash_1234567890",
        "60d3b41abdacab0026a733c6_invalid",
        "non_existent_hash",
    ]