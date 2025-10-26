from users import register_user, login_user, load_data
from products import initialize_products, show_products, add_product
from cart import add_to_cart, view_cart
import json
initialize_products(force_reset=False)




def show_purchase_history(username):
    data = load_data()
    purchases = [p for p in data.get("purchases", []) if p["user"] == username]

    if not purchases:
        print(" Sizda hali hech qanday xarid yo‘q.\n")
    else:
        print(f"\n {username} xarid tarixi:\n")
        for p in purchases:
            print(f" {', '.join(p['items'])} — ${p['total']}")
        print()


def show_all_purchases():
    data = load_data()
    if not data.get("purchases"):
        print(" Hali hech kim xarid qilmagan.\n")
    else:
        print("\n Barcha foydalanuvchilarning xaridlari:\n")
        for p in data["purchases"]:
            print(f" {p['user']} — {', '.join(p['items'])} (${p['total']})")
        print()


def admin_menu(username):
    while True:
        print(f"\n Admin menyusi ({username})")
        print("1. Barcha mahsulotlarni ko‘rish")
        print("2. Yangi mahsulot qo‘shish")
        print("3. Barcha foydalanuvchilarni ko‘rish")
        print("4. Barcha xaridlarni ko‘rish")
        print("0. Chiqish")

        choice = input("Tanlov: ")

        if choice == "1":
            show_products()
        elif choice == "2":
            add_product()
        elif choice == "3":
            data = load_data()
            print("\n Barcha foydalanuvchilar:")
            for u in data["users"]:
                print(f"- {u['username']} ({u['role']})")
            print()
        elif choice == "4":
            show_all_purchases()
        elif choice == "0":
            print(" Tizimdan chiqildi.\n")
            break
        else:
            print(" Noto‘g‘ri tanlov.\n")


def user_menu(username):
    while True:
        print(f"\n {username} menyusi")
        print("1. Mahsulotlarni ko‘rish")
        print("2. Savatchaga mahsulot qo‘shish")
        print("3. Savatchani ko‘rish / xarid qilish")
        print("4. Xarid tarixini ko‘rish")
        print("0. Chiqish")

        choice = input("Tanlov: ")

        if choice == "1":
            show_products()
        elif choice == "2":
            add_to_cart(username)
        elif choice == "3":
            view_cart(username)
        elif choice == "4":
            show_purchase_history(username)
        elif choice == "0":
            print(" Tizimdan chiqildi.\n")
            break
        else:
            print(" Noto‘g‘ri tanlov.\n")


def main_menu():
    while True:
        print("\n======== E-MAGAZINE  ========")
        print("1. Ro‘yxatdan o‘tish")
        print("2. Tizimga kirish")
        print("0. Chiqish\n")

        choice = input("Tanlov: ")

        if choice == "1":
            register_user()
        elif choice == "2":
            user = login_user()
            if user:
                if user["role"] == "admin":
                    admin_menu(user["username"])
                else:
                    user_menu(user["username"])
        elif choice == "0":
            print(" Dastur to‘xtatildi.")
            break
        else:
            print(" Noto‘g‘ri tanlov.\n")


if __name__ == "__main__":
    main_menu()
