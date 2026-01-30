from flask import Flask, request, jsonify
from flask_cors import CORS

from database import db, User, Product, Order, Transport


# --------------------
# APP CONFIG
# --------------------
app = flask(__name__)
CORS(app,resources={r"/":{"origins":""}})

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///farmmarket.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False


# Connect DB
db.init_app(app)


# Create Tables
with app.app_context():
    db.create_all()


# --------------------
# REGISTER
# --------------------
@app.route("/register", methods=["POST"])
def register():

    data = request.json

    user = User(
        name=data["name"],
        mobile=data["mobile"],
        password=data["password"],
        role=data["role"]
    )

    db.session.add(user)
    db.session.commit()

    return jsonify({"message": "Registered Successfully"})


# --------------------
# LOGIN
# --------------------
@app.route("/login", methods=["POST"])
def login():

    data = request.json

    user = User.query.filter_by(
        mobile=data["mobile"],
        password=data["password"]
    ).first()

    if user:
        return jsonify({
            "id": user.id,
            "name": user.name,
            "role": user.role
        })

    return jsonify({"message": "Invalid Login"}), 401


# --------------------
# ADD PRODUCT (Farmer)
# --------------------
@app.route("/add-product", methods=["POST"])
def add_product():

    data = request.json

    product = Product(
        farmer_id=data["farmer_id"],
        name=data["name"],
        quantity=data["quantity"],
        price=data["price"],
        location=data["location"]
    )

    db.session.add(product)
    db.session.commit()

    return jsonify({"message": "Product Added"})


# --------------------
# VIEW PRODUCTS (Vendor)
# --------------------
@app.route("/products")
def products():

    result = []

    for p in Product.query.all():
        result.append({
            "id": p.id,
            "name": p.name,
            "quantity": p.quantity,
            "price": p.price,
            "location": p.location,
            "farmer_id": p.farmer_id
        })

    return jsonify(result)


# --------------------
# PLACE ORDER
# --------------------
@app.route("/order", methods=["POST"])
def order():

    data = request.json

    order = Order(
        product_id=data["product_id"],
        vendor_id=data["vendor_id"],
        quantity=data["quantity"],
        status="Pending"
    )

    db.session.add(order)
    db.session.commit()

    return jsonify({"message": "Order Placed"})


# --------------------
# ADD TRANSPORT
# --------------------
@app.route("/add-transport", methods=["POST"])
def add_transport():

    data = request.json

    transport = Transport(
        order_id=data["order_id"],
        vehicle=data["vehicle"],
        driver=data["driver"],
        contact=data["contact"],
        status="On the Way"
    )

    db.session.add(transport)
    db.session.commit()

    return jsonify({"message": "Transport Assigned"})


# --------------------
# VIEW ORDERS
# --------------------
@app.route("/orders")
def orders():

    result = []

    for o in Order.query.all():
        result.append({
            "id": o.id,
            "product_id": o.product_id,
            "vendor_id": o.vendor_id,
            "quantity": o.quantity,
            "status": o.status
        })

    return jsonify(result)


# --------------------
# START SERVER
# --------------------
if __name__ == "__main__":
    app.run(debug=True)

