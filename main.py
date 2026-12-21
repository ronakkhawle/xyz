
from fastapi import FastAPI

app = FastAPI(title="PyKart API")

# ---------------------------------------------------------------
# Store data
# ---------------------------------------------------------------
products = {
    "P101": {"name": "Smartphone X1", "category": "Mobiles", "price": 14999, "stock": 10},
    "P102": {"name": "Wireless Earbuds", "category": "Mobiles", "price": 1999, "stock": 4},
    "P103": {"name": "Cotton T-Shirt", "category": "Fashion", "price": 499, "stock": 40},
    "P104": {"name": "Running Shoes", "category": "Fashion", "price": 2499, "stock": 0},
    "P105": {"name": "Python Basics Book", "category": "Books", "price": 399, "stock": 15},
}

cart = {"P101": 1, "P103": 3, "P105": 2}

recent_orders = ["P103", "P101", "P103", "P105", "P101", "P103"]


# Home page
@app.get("/")
def home():
    return {"message": "Welcome to PyKart! Open /docs to see every page of the API."}


# Ticket 1 - All products list
@app.get("/products")
def all_products():
    names = []
    for product in products.values():
        names.append(product["name"])

    return {"count": len(names), "products": names}


# Ticket 2 - Cart total
@app.get("/cart-total")
def cart_total():
    total = 0
    items = 0

    for product_id, quantity in cart.items():
        price = products[product_id]["price"]
        total += price * quantity
        items += quantity

    return {"items": items, "total": total}


# Ticket 3 - Price table rows
@app.get("/price-table/{product_id}")
def price_table(product_id: str, max_qty: int = 5):
    product_id = product_id.strip().upper()

    if product_id not in products:
        return {"error": "Product not found"}

    price = products[product_id]["price"]
    prices = {}

    for qty in range(1, max_qty + 1):
        prices[str(qty)] = price * qty

    return {"product": products[product_id]["name"], "prices": prices}


# Ticket 4 - Sale countdown
@app.get("/sale-countdown")
def sale_countdown(start: int = 5):
    numbers = []

    for second in range(start, 0, -1):
        numbers.append(second)

    return {"countdown": numbers, "message": "Flash sale is live!"}


# Ticket 5 - Masked phone number
@app.get("/mask-phone")
def mask_phone(phone: str):
    phone = phone.replace(" ", "")

    masked = "*" * (len(phone) - 4) + phone[-4:]

    return {"masked": masked}


# Ticket 6 - Buy within budget
@app.get("/budget-buy")
def budget_buy(product_id: str, budget: int):
    product_id = product_id.strip().upper()

    if product_id not in products:
        return {"error": "Product not found"}

    price = products[product_id]["price"]
    count = 0
    spent = 0

    while spent + price <= budget:
        spent += price
        count += 1

    return {
        "product": products[product_id]["name"],
        "count": count,
        "spent": spent,
        "left": budget - spent
    }


# Ticket 7 - In-stock products
@app.get("/in-stock")
def in_stock():
    available = []

    for product in products.values():
        if product["stock"] == 0:
            continue

        available.append(product["name"])

    return {"in_stock": available}


# Ticket 8 - Product search
@app.get("/search")
def search(q: str):
    q = q.strip().lower()
    result = "No product found"
    checked = 0

    for product_id, product in products.items():
        checked += 1

        if q in product["name"].lower():
            result = product_id + " - " + product["name"]
            break

    return {"result": result, "products_checked": checked}


# Ticket 9 - Recently bought
@app.get("/recently-bought")
def recently_bought():
    unique = set()

    for product_id in recent_orders:
        unique.add(products[product_id]["name"])

    return {"recently_bought": sorted(unique)}


# Ticket 10 - Products per category
@app.get("/category-count")
def category_count():
    counts = {}

    for product in products.values():
        category = product["category"]

        if category in counts:
            counts[category] += 1
        else:
            counts[category] = 1

    return {"counts": counts}
