class Message:
    DUPLICATE_USER = "User already exists"  # Пользователь уже существует
    NO_REQUIRED_DATA = "Email, password and name are required fields" # Не все обязательные поля заполнены
    INCORRECT_DATA_AUTH = "email or password are incorrect" # Неверный логин или пароль
    UNAUTHORIZED = "You should be authorised" # Пользователь не авторизован
    NO_INGREDIENT =  "Ingredient ids must be provided" # Не указаны ингредиенты

class TestData:
    INVALID_INGREDIENT_HASH = ["invalid_hash_123"]  # Невалидный хеш ингредиента
