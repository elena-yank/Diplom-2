import requests
import urls
import allure

class OrdersMethods:
    @staticmethod
    @allure.step("Отправка POST-запроса на создание заказа")
    def create_order(access_token,body):
        return requests.post(urls.Url.ORDER_URL, headers={"Authorization": access_token}, json=body)

    @staticmethod
    @allure.step("Отправка GET-запроса на получение заказов пользователя")
    def get_user_orders(access_token):
        return requests.get(urls.Url.ORDER_URL , headers={"Authorization": access_token} )

