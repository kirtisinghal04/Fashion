from flask import jsonify
from app.extensions import mongo

def get_products():
    products = list(mongo.db.products.find())
    return jsonify(products)

def add_product(request):
    data = request.json
    mongo.db.products.insert_one(data)
    return jsonify({'success': True, 'message': 'Product added successfully'})