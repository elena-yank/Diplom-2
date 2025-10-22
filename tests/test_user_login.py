import allure
import data
from generators import generate_user_body
from methods.user_methods import UsersMethods

class TestUserLogin:

    @allure.title('Успешная авторизация пользователя')
    @allure.description('Создаём нового пользователя и проверяем, что он может авторизоваться с указанными логином и паролем')
    def test_user_can_login(self, generate_user_data):
        user_data = generate_user_data[0]
        UsersMethods.create_user(user_data)
        response = UsersMethods.login_user(generate_user_data[1], generate_user_data[2])
        assert response.status_code == 200
        assert response.json().get("accessToken", "").startswith("Bearer")


    @allure.title('Ошибка при авторизации несуществующего пользователя')
    @allure.description('Проверяем, что попытка входа с логином и паролем несуществующего пользователя возвращает код 401 и соответствующее сообщение об ошибке.')
    def test_login_with_nonexistent_user(self):
        fake_user = generate_user_body()
        test_email = fake_user['email']
        test_password = fake_user['password']
        response = UsersMethods.login_user(test_email, test_password)
        assert response.status_code == 401
        assert response.json().get("message") == data.Message.INCORRECT_DATA_AUTH


