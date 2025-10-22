import pytest
import allure

from methods.order_methods import OrdersMethods
from data import Message, TestData
from helper import get_user_access_token


@allure.feature('Создание заказа')
class TestOrderCreation:

    @allure.title('Успешное создание заказа авторизованным пользователем с валидными ингредиентами')
    def test_create_order_with_auth_and_ingredients_success(self, create_and_delete_user, get_available_ingredients):
        user_data = create_and_delete_user

        with allure.step('Авторизация пользователя и получение токена доступа'):
            access_token = get_user_access_token(user_data)

        with allure.step('Отправка POST-запроса на создание заказа с валидными ингредиентами и токеном авторизации'):
            body = {"ingredients": get_available_ingredients}
            response = OrdersMethods.create_order(access_token, body)

        with allure.step('Проверка, что код ответа 200 и заказ успешно создан'):
            assert response.status_code == 200
            assert response.json()["success"] == True

    @allure.title('Создание заказа без ингредиентов возвращает ошибку 400')
    def test_create_order_without_ingredients_error_400(self, create_and_delete_user):
        user_data = create_and_delete_user

        with allure.step('Авторизация пользователя и получение токена доступа'):
            access_token = get_user_access_token(user_data)

        with allure.step('Отправка POST-запроса на создание заказа с пустым списком ингредиентов'):
            body = {"ingredients": []}
            response = OrdersMethods.create_order(access_token, body)

        with allure.step('Проверка, что код ответа 400 и возвращается сообщение об ошибке "Ingredient ids must be provided"'):
            assert response.status_code == 400
            assert response.json()["message"] == Message.NO_INGREDIENT

    @allure.title('Создание заказа с невалидным хешем ингредиента возвращает ошибку 500')
    def test_create_order_with_invalid_hash_error_500(self, create_and_delete_user):
        user_data = create_and_delete_user

        with allure.step('Авторизация пользователя и получение токена доступа'):
            access_token = get_user_access_token(user_data)

        with allure.step('Отправка POST-запроса на создание заказа с невалидным хешем ингредиента'):
            body = {"ingredients": TestData.INVALID_INGREDIENT_HASH}
            response = OrdersMethods.create_order(access_token, body)

        with allure.step('Проверка, что код ответа 500 (внутренняя ошибка сервера)'):
            assert response.status_code == 500

    @allure.title('Создание заказа без авторизации возвращает ошибку 401')
    def test_create_order_without_auth_error_401(self, get_available_ingredients):
        with allure.step('Отправка POST-запроса на создание заказа без токена авторизации'):
            body = {"ingredients": get_available_ingredients}
            response = OrdersMethods.create_order(None, body)

        with allure.step('Проверка, что код ответа 401 и возвращается сообщение об ошибке "You should be authorised"'):
            assert response.status_code == 401  # Ожидаем 401 по документации, но сервер возвращает 200, тест будет падать
            assert response.json()["message"] == Message.UNAUTHORIZED