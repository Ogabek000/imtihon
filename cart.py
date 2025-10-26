import json
import os


def load_data():
    if not os.path.exists("database.json"):
        with open("database.json", "w") as f:
            json.dump({"users": [], "products": [], "carts": [], "purchases": []}, f)

    with open("database.json", "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {"users": [], "products": [], "carts": [], "purchases": []}


def save_data(data):
    with open("database.json", "w") as f:
        json.dump(data, f, indent=4)


def add_to_cart(username):
    data = load_data()
    show_products(data)
    product_id = int(input("Mahsulot ID raqamini kiriting: "))
    quantity = int(input("Nechta olasiz: "))

    for p in data["products"]:
        if p["id"] == product_id:
            if p["quantity"] >= quantity:
                data["carts"].append({
                    "user": username,
                    "product": p["name"],
                    "quantity": quantity,
                    "price": p["price"] * quantity
                })
                p["quantity"] -= quantity
                save_data(data)
                print(f" {p['name']} savatchaga qo‘shildi!\n")
            else:
                print(" Yetarli mahsulot yo‘q.\n")
            return
    print(" Noto‘g‘ri ID.\n")


def show_products(data):
    print("\n Mahsulotlar ro‘yxati:\n")
    for p in data["products"]:
        print(f"{p['id']}. {p['name']} — ${p['price']} (Soni: {p['quantity']})")
    print()


def view_cart(username):
    data = load_data()
    cart_items = [c for c in data["carts"] if c["user"] == username]

    if not cart_items:
        print(" Savatchangiz bo‘sh!\n")
        return

    total = sum(item["price"] for item in cart_items)
    print(f"\n {username} savatchasi:\n")
    for item in cart_items:
        print(f"- {item['product']} x{item['quantity']} = ${item['price']}")
    print(f" Umumiy: ${total}\n")

    choice = input("Xaridni amalga oshirasizmi? (ha/yo‘q): ").lower()
    if choice == "ha":
        complete_purchase(username, cart_items, total)
        data["carts"] = [c for c in data["carts"] if c["user"] != username]
        save_data(data)
        print(" Xarid amalga oshirildi!\n")


def complete_purchase(username, items, total):
    data = load_data()
    if "purchases" not in data:
        data["purchases"] = []

    purchase_record = {
        "user": username,
        "items": [item["product"] for item in items],
        "total": total
    }
    data["purchases"].append(purchase_record)
    save_data(data)
