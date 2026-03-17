import random
import string
import re
from datetime import datetime


# =======================
# 1. User Class
# =======================
class User:
    def __init__(self, user_id, name, surname, birthday):
        self.user_id = user_id
        self.name = name
        self.surname = surname
        self.birthday = birthday
        self.email = ""
        self.password = ""

    def get_details(self):
        return f"ID: {self.user_id}, Name: {self.name} {self.surname}, Email: {self.email}"

    def get_age(self):
        today = datetime.now()
        return today.year - self.birthday.year - (
            (today.month, today.day) < (self.birthday.month, self.birthday.day)
        )


# =======================
# 2. UserService Class
# =======================
class UserService:
    users = {}

    @classmethod
    def add_user(cls, user):
        cls.users[user.user_id] = user

    @classmethod
    def find_user(cls, user_id):
        return cls.users.get(user_id)

    @classmethod
    def delete_user(cls, user_id):
        if user_id in cls.users:
            del cls.users[user_id]

    @classmethod
    def update_user(cls, user_id, user_update):
        user = cls.users.get(user_id)
        if user:
            user.name = user_update.name
            user.surname = user_update.surname
            user.email = user_update.email
            user.password = user_update.password

    @classmethod
    def get_number(cls):
        return len(cls.users)


# =======================
# 3. UserUtil Class
# =======================
class UserUtil:

    @staticmethod
    def generate_user_id():
        year = str(datetime.now().year)[-2:]
        random_digits = ''.join(random.choices(string.digits, k=7))
        return int(year + random_digits)

    @staticmethod
    def generate_password():
        while True:
            password = ''.join(random.choices(
                string.ascii_letters + string.digits + "!@#$%^&*",
                k=8
            ))
            if UserUtil.is_strong_password(password):
                return password

    @staticmethod
    def is_strong_password(password):
        return (
            len(password) >= 8 and
            re.search(r"[A-Z]", password) and
            re.search(r"[a-z]", password) and
            re.search(r"\d", password) and
            re.search(r"[!@#$%^&*]", password)
        )

    @staticmethod
    def generate_email(name, surname, domain):
        return f"{name.lower()}.{surname.lower()}@{domain}"

    @staticmethod
    def validate_email(email):
        pattern = r"^[a-z]+\.[a-z]+@[a-z]+\.[a-z]+$"
        return re.match(pattern, email) is not None


# =======================
# SAMPLE RUN
# =======================
if __name__ == "__main__":
    user_id = UserUtil.generate_user_id()
    user = User(user_id, "Ali", "Khan", datetime(2000, 1, 1))

    user.email = UserUtil.generate_email("Ali", "Khan", "gmail.com")
    user.password = UserUtil.generate_password()

    UserService.add_user(user)

    print(user.get_details())
    print("Age:", user.get_age())
    print("Total users:", UserService.get_number())