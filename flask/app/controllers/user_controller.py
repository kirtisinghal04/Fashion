from flask import jsonify
from app.extensions import mongo
from werkzeug.security import generate_password_hash, check_password_hash

from flask import jsonify
from app.extensions import mongo
from werkzeug.security import generate_password_hash

def register_user(request):
    data = request.json  # Parse JSON data from the request
    if not data.get('email') or not data.get('password') or not data.get('name'):
        return jsonify({'success': False, 'message': 'Missing required fields'}), 400

    # Check if the user already exists
    # if mongo.db.users.find_one({'email': data['email']}):
    #     return jsonify({'success': False, 'message': 'User already exists'}), 409

    # Hash the password for security
    data['password'] = generate_password_hash(data['password'])

    # Insert the user into the database
    mongo.db.users.insert_one({
        'name': data['name'],
        'email': data['email'],
        'password': data['password'],
        'phone': data.get('phone', None),
        'cart_data': data.get('cart_data', {})
    })

    return jsonify({'success': True, 'message': 'User registered successfully'}), 201

def login_user(request):
    data = request.json
    user = mongo.db.users.find_one({'email': data['email']})
    if user and check_password_hash(user['password'], data['password']):
        return jsonify({'success': True, 'message': 'Login successful'})
    return jsonify({'success': False, 'message': 'Invalid credentials'})