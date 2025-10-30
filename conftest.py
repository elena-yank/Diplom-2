import pytest
from methods.user_methods import UsersMethods
from generators import generate_user_body, generate_order_body

@pytest.fixture
def generate_user_data(): # Фикстура для генерации данных нового пользователя
    user_body = generate_user_body()
    email = user_body['email']
    password = user_body['password']
    yield [user_body, email, password]
    access_token = UsersMethods.get_user_accessToken(email, password)
    UsersMethods.delete_user(access_token)

@pytest.fixture
def create_and_delete_user():
    """Фикстура для создания и удаления пользователя"""
    user_body = generate_user_body()
    email = user_body['email']
    password = user_body['password']
    # Создаем пользователя
    response = UsersMethods.create_user(user_body)
    if response.status_code == 200:
        yield user_body
        # Удаляем пользователя после теста
        access_token = UsersMethods.get_user_accessToken(email, password)
        UsersMethods.delete_user(access_token)
    else:
        yield user_body

@pytest.fixture
def get_available_ingredients():
    """Фикстура для получения доступных ингредиентов"""
    order_body = generate_order_body()
    return order_body["ingredients"]
