from faker import Faker


def generate_fake_user():
    fake =Faker()
    return {
        "email": fake.email(),
        "password": fake.password(),
    }