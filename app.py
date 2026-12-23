
from flask import Flask, jsonify
import os

app = Flask(__name__)

# Grocery products
products = [
    {"id": 1, "name": "Rice", "price": 60},
    {"id": 2, "name": "Milk", "price": 30},
    {"id": 3, "name": "Sugar", "price": 45},
    {"id": 4, "name": "Tomatoes", "price": 40},
    {"id": 5, "name": "Potatoes", "price": 35}
]

cart = []
orders = []

# Homepage
@app.route("/")
def home():
    return """
    <h1>ONLINE GROCERY DELIVERY</h1>
    <h2>Welcome to grocery store</h2>
    <p>Python Flask Cloud Application</p>
    <a href="/products">View Products</a><br><br>
    <a href="/cart">View Cart</a><br><br>
    <a href="/add-cart">Add Rice to Cart</a><br><br>
    <a href="/orders" >Place Order</a>
    """

# View Products
@app.route("/products", methods=["GET"])
def view_products():
    return jsonify(products)

# Add Rice to Cart
@app.route("/add-cart", methods=["GET"])
def add_cart():
    cart.append(products[0])

    return jsonify({
        "message": "Rice added to cart",
        "cart": cart
    })

# View Cart
@app.route("/cart", methods=["GET"])
def view_cart():
    return jsonify(cart)

# Place Order
@app.route("/orders", methods=["GET"])
def place_order():

    if not cart:
        return jsonify({"message": "Cart is empty"})

    total = sum(item["price"] for item in cart)

    order = {
        "order_id": len(orders) + 1,
        "total": total,
        "status": "Order confirmed"
    }

    orders.append(order)
    cart.clear()

    return jsonify(order)

# View Orders
@app.route("/all-orders", methods=["GET"])
def view_orders():
    return jsonify(orders)

# Run Application
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=True
    )
