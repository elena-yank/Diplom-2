import random
from faker import Faker

fake = Faker()

def generate_user_body(): # Генератор пользователя
    return {
        "email": str(fake.email()),
        "password": str(fake.random_int(min=1000, max=9999)),
        "name": str(fake.first_name())
        }

def generate_test_data(): # Генерация набора тестовых данных
       return [ ("email", str(fake.email())),
        ("password", str(fake.random_int(min=1000, max=9999))),
        ("name", "NewName")  ]

def generate_order_body(): # Генератор заказа
    ingr_hash = ["61c0c5a71d1f82001bdaaa78",
                 "61c0c5a71d1f82001bdaaa7a",
                 "61c0c5a71d1f82001bdaaa79",
                 "61c0c5a71d1f82001bdaaa77",
                 "61c0c5a71d1f82001bdaaa77",
                 "61c0c5a71d1f82001bdaaa75",
                 "61c0c5a71d1f82001bdaaa6d",
                 "61c0c5a71d1f82001bdaaa6f",
                 "61c0c5a71d1f82001bdaaa6c",
                 "61c0c5a71d1f82001bdaaa74",
                 "61c0c5a71d1f82001bdaaa73",
                 "61c0c5a71d1f82001bdaaa6e",
                 "61c0c5a71d1f82001bdaaa72",
                 "61c0c5a71d1f82001bdaaa71",
                 "61c0c5a71d1f82001bdaaa70"
                 ]
    return { "ingredients":random.sample(ingr_hash,3)}

