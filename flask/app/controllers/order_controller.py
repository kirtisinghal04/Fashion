from flask import jsonify
from app.extensions import mongo

def create_order(request):
    data = request.json
    mongo.db.orders.insert_one(data)
    return jsonify({'success': True, 'message': 'Order created successfully'})

def get_orders():
    orders = list(mongo.db.orders.find())
    return jsonify(orders)