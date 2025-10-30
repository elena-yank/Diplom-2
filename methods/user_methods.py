import requests
import data
import urls
import allure


class UsersMethods:
    @staticmethod
    @allure.step("Отправка POST-запроса на создание пользователя")
    def create_user(body):   # Создание нового пользователя
        return requests.post(urls.Url.CREATE_USER_URL, json=body)

    @staticmethod
    @allure.step("Отправка POST-запроса на авторизацию пользователя")
    def login_user( email, password): # Авторизация пользователя
        email_password = {'email': email, 'password':  password }
        return requests.post(urls.Url.LOGIN_USER_URL, json=email_password)

    @staticmethod
    @allure.step("Отправка DELETE-запроса на удаление пользователя")
    def delete_user(access_token): # Удаление пользователя
        return requests.delete(urls.Url.USER_URL, headers={ "Authorization": access_token })

    @staticmethod
    @allure.step("Отправка PATCH-запроса на обновление данных пользователя")
    def update_user(body, access_token):  # Обновление данных пользователя
        return requests.patch(urls.Url.USER_URL, headers={"Authorization": access_token}, json=body)

    @staticmethod
    @allure.step("Отправка POST-запроса на получение токена доступа пользователя")
    def get_user_accessToken( email, password): # Получение токена
        email_password = {'email': email, 'password':  password }
        responce = requests.post(urls.Url.LOGIN_USER_URL, json=email_password)
        if responce.status_code == 200:
            return responce.json()['accessToken']

    @staticmethod
    @allure.step("Отправка GET-запроса на получение информации о пользователе")
    def get_user_info(access_token):  # Получение информации о пользователе
        return requests.get(urls.Url.USER_URL, headers={"Authorization": access_token})