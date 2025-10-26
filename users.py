import json
import os


def load_data():

    if not os.path.exists("database.json"):
        with open("database.json", "w") as f:
            json.dump({"users": [], "products": []}, f)
    with open("database.json", "r") as f:
        return json.load(f)


def save_data(data):

    with open("database.json", "w") as f:
        json.dump(data, f, indent=4)


def create_admin_if_not_exists():

    data = load_data()
    admins = [u for u in data["users"] if u["role"] == "admin"]

    if not admins:
        admin = {
            "username": "admin",
            "password": "admin123",
            "role": "admin",
            "cart": []
        }
        data["users"].append(admin)
        save_data(data)
        print(" Admin account yaratildi: login=admin, parol=admin123\n")


def register_user():

    data = load_data()
    username = input("Foydalanuvchi nomi: ")

    for u in data["users"]:
        if u["username"] == username:
            print(" Bu foydalanuvchi allaqachon mavjud!\n")
            return

    password = input("Parol: ")

    new_user = {
        "username": username,
        "password": password,
        "role": "user",
        "cart": []
    }

    data["users"].append(new_user)
    save_data(data)
    print(f" {username} ro‘yxatdan o‘tdi!\n")


def login_user():

    create_admin_if_not_exists()
    data = load_data()

    username = input("Foydalanuvchi nomi: ")
    password = input("Parol: ")

    for user in data["users"]:
        if user["username"] == username and user["password"] == password:
            print(f" Xush kelibsiz, {username}!\n")
            return user

    print(" Login yoki parol xato!\n")
    return None
