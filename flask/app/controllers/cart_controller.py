from flask import jsonify
from app.extensions import mongo

def get_cart(request):
    user_id = request.args.get('user_id')
    cart = mongo.db.carts.find_one({'user_id': user_id})
    return jsonify(cart)

def update_cart(request):
    data = request.json
    mongo.db.carts.update_one({'user_id': data['user_id']}, {'$set': data}, upsert=True)
    return jsonify({'success': True, 'message': 'Cart updated successfully'})