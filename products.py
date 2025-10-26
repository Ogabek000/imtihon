import json
import os

PRODUCTS_FILE = "products.json"

def load_products():
    if not os.path.exists(PRODUCTS_FILE):
        return []
    with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []


def save_products(products):
    with open(PRODUCTS_FILE, "w", encoding="utf-8") as f:
        json.dump(products, f, indent=4, ensure_ascii=False)



def initialize_products(force_reset=False):
    products = load_products()


    if products and not force_reset:
        return


    default_products = [
        {"id": 1, "name": "Telefon", "price": 1200000, "stock": 10},
        {"id": 2, "name": "Noutbuk", "price": 5500000, "stock": 5},
        {"id": 3, "name": "Quloqchin", "price": 350000, "stock": 15},
        {"id": 4, "name": "Smart soat", "price": 750000, "stock": 8},
        {"id": 5, "name": "Kamera", "price": 4300000, "stock": 4}
    ]

    save_products(default_products)



def add_product(name, price, stock):
    products = load_products()
    new_id = max([p["id"] for p in products], default=0) + 1

    new_product = {
        "id": new_id,
        "name": name,
        "price": price,
        "stock": stock
    }

    products.append(new_product)
    save_products(products)
    print(f"\n Mahsulot qo‘shildi: {name}")


def show_products():
    products = load_products()
    if not products:
        print("\n️ Mahsulotlar mavjud emas.")
        return

    print("\n Mahsulotlar ro‘yxati:")
    for p in products:
        print(f"ID: {p['id']} | Nomi: {p['name']} | Narxi: {p['price']} so‘m | Soni: {p['stock']}")

def get_product_by_id(product_id):
    products = load_products()
    for p in products:
        if p["id"] == product_id:
            return p
    return None


def update_product_stock(product_id, quantity):
    products = load_products()
    for p in products:
        if p["id"] == product_id:
            if p["stock"] >= quantity:
                p["stock"] -= quantity
                save_products(products)
                return True
            else:
                print(" Yetarli mahsulot mavjud emas.")
                return False
    print(" Bunday mahsulot topilmadi.")
    return False



def record_purchase(username, product_name, quantity, total_price):
    history_file = "purchase_history.json"

    if not os.path.exists(history_file):
        data = []
    else:
        with open(history_file, "r", encoding="utf-8") as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError:
                data = []

    data.append({
        "user": username,
        "product": product_name,
        "quantity": quantity,
        "total_price": total_price
    })

    with open(history_file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
