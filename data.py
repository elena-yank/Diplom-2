class Url:
    BASE_URL = 'https://stellarburgers.education-services.ru/' # Основная ссылка на приложение
    CREATE_USER_URL =  f'{BASE_URL}/api/auth/register' # Регистрация пользователя (POST)
    LOGIN_USER_URL = f'{BASE_URL}/api/auth/login' # Авторизация пользователя (POST)
    USER_URL = f'{BASE_URL}/api/auth/user' # Получение/изменение данных пользователя (GET/PATCH)
    ORDER_URL = f'{BASE_URL}/api/orders' # Создание/получение информации о заказе (POST/GET)

class Message:
    DUPLICATE_USER = "User already exists"  # Пользователь уже существует
    NO_REQUIRED_DATA = "Email, password and name are required fields" # Не все обязательные поля заполнены
    INCORRECT_DATA_AUTH = "email or password are incorrect" # Неверный логин или пароль
    UNAUTHORIZED = "You should be authorised" # Пользователь не авторизован
    NO_INGREDIENT =  "Ingredient ids must be provided" # Не указаны ингредиенты

class TestData:
    INVALID_INGREDIENT_HASH = ["invalid_hash_123"]  # Невалидный хеш ингредиента
