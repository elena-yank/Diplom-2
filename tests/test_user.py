import allure
import data
from generators import generate_user_body
from methods.user_methods import UsersMethods

class TestCreateUser:

    @allure.title('Успешное создание нового пользователя')
    @allure.description('Проверяем, что сервер успешно создаёт пользователя: код ответа 200 и {"success": true}.')
    def test_user_registration_successful(self, generate_user_data):
        new_user_data = generate_user_data[0]
        response = UsersMethods.create_user(new_user_data)
        assert response.status_code == 200
        assert response.json().get("success") is True

    @allure.title('Ошибка при попытке создать пользователя с уже существующими данными')
    @allure.description('Создаём двух пользователей с одинаковыми email, паролем и именем и проверяем, что сервер возвращает ошибку.')
    def test_cannot_create_duplicate_user(self, generate_user_data):
        first_response = UsersMethods.create_user(generate_user_data[0])
        second_response = UsersMethods.create_user(generate_user_data[0])
        assert first_response.status_code == 200
        assert second_response.status_code == 403
        assert second_response.json().get("message") == data.Message.DUPLICATE_USER


    @allure.title('Ошибка при создании пользователя без указания email')
    @allure.description('Отправляем запрос на создание пользователя без поля email и проверяем, что сервер возвращает ошибку.')
    def test_registration_fails_without_email(self):
        new_user = generate_user_body()
        new_user.pop("email")
        response = UsersMethods.create_user(new_user)
        assert response.status_code == 403
        assert response.json().get("message") == data.Message.NO_REQUIRED_DATA

    @allure.title('Ошибка при создании пользователя без пароля')
    @allure.description(
        'Отправляем запрос на создание пользователя без поля password и проверяем, что сервер возвращает ошибку с сообщением о недостаточности данных для регистрации.')
    def test_registration_fails_without_password(self):
        new_user_data = generate_user_body()
        new_user_data.pop("password")
        response = UsersMethods.create_user(new_user_data)
        assert response.status_code == 403
        assert response.json().get("message") == data.Message.NO_REQUIRED_DATA