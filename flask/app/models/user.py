from flask_pymongo import ObjectId

class User:
    def __init__(self, name, email, password, phone=None, cart_data=None):
        self.name = name
        self.email = email
        self.password = password
        self.phone = phone
        self.cart_data = cart_data or {}