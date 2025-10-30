class Url:
    BASE_URL = 'https://stellarburgers.education-services.ru/'  # Основная ссылка на приложение
    CREATE_USER_URL = f'{BASE_URL}/api/auth/register'  # Регистрация пользователя (POST)
    LOGIN_USER_URL = f'{BASE_URL}/api/auth/login'  # Авторизация пользователя (POST)
    USER_URL = f'{BASE_URL}/api/auth/user'  # Получение/изменение данных пользователя (GET/PATCH)
    ORDER_URL = f'{BASE_URL}/api/orders'  # Создание/получение информации о заказе (POST/GET)