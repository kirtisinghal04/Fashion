from flask import Blueprint, request
from app.controllers.cart_controller import get_cart, update_cart

bp = Blueprint('cart_routes', __name__)

@bp.route('/', methods=['GET'])
def get_user_cart():
    return get_cart(request)

@bp.route('/', methods=['PUT'])
def update_user_cart():
    return update_cart(request)