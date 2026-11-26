products = {
    1: {"name": "Laptop", "price": 1200, "stock": 5},
    2: {"name": "Mouse", "price": 25, "stock": 20},
    3: {"name": "Keyboard", "price": 75, "stock": 10}
}

cart = []
orders = []


def show_products():
    for pid, p in products.items():
        print(pid, p["name"], p["price"], p["stock"])


def add_to_cart(pid, quantity):
    if pid not in products:
        print("Product not found")
        return
    if products[pid]["stock"] < quantity:
        print("Not enough stock")
        return
    cart.append({"pid": pid, "quantity": quantity})
    print("Added to cart")


def calculate_total():
    total = 0
    for item in cart:
        total += products[item["pid"]]["price"]  item["quantity"]
    return total


def checkout(customer, discount=0):
    if not cart:
        print("Cart is empty")
        return
    total = calculate_total()
    total -= total  discount / 100
    for item in cart:
        products[item["pid"]]["stock"] -= item["quantity"]
    orders.append({"customer": customer, "total": total})
    cart.clear()
    print("Order completed:", total)


def show_orders():
    for order in orders:
        print(order["customer"], order["total"])


show_products()
add_to_cart(1, 2)
add_to_cart(2, 3)
checkout("Ali", 10)
show_orders()

