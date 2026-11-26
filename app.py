from flask import Flask, jsonify, request
from models import db, User, Product, Order

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///inventory.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()
    # We need at least one user in the database so the checkout route works
    if not User.query.first():
        default_user = User(username="prajith", role="admin")
        db.session.add(default_user)
        db.session.commit()

@app.route('/')
def home():
    return jsonify({"message": "Welcome to the Secure Inventory API"})

@app.route('/products', methods=['POST'])
def add_product():
    data = request.get_json()
    if not data or 'name' not in data or 'price' not in data or 'stock' not in data:
        return jsonify({"error": "Missing data. Need name, price, and stock."}), 400
        
    new_product = Product(name=data['name'], price=data['price'], stock=data['stock'])
    db.session.add(new_product)
    db.session.commit()
    
    return jsonify({"message": "Product added successfully!", "product_id": new_product.id}), 201

@app.route('/products', methods=['GET'])
def get_products():
    all_products = Product.query.all()
    output = []
    for p in all_products:
        output.append({"id": p.id, "name": p.name, "price": p.price, "stock": p.stock})
    return jsonify({"inventory": output}), 200

@app.route('/checkout', methods=['POST'])
def checkout():
    data = request.get_json()
    if not data or 'user_id' not in data or 'product_id' not in data or 'quantity' not in data:
        return jsonify({"error": "Missing data. Need user_id, product_id, and quantity."}), 400
        
    user = User.query.get(data['user_id'])
    product = Product.query.get(data['product_id'])
    
    if not user:
        return jsonify({"error": "User not found."}), 404
    if not product:
        return jsonify({"error": "Product not found."}), 404
        
    if product.stock < data['quantity']:
        return jsonify({"error": f"Out of stock. Only {product.stock} left."}), 400
        
    total = product.price * data['quantity']
    product.stock -= data['quantity']
    
    new_order = Order(user_id=data['user_id'], product_id=data['product_id'], quantity=data['quantity'], total_price=total)
    db.session.add(new_order)
    db.session.commit()
    
    return jsonify({"message": "Order placed!", "total_price": total, "remaining_stock": product.stock}), 201

if __name__ == '__main__':
    app.run(debug=True)