from flask import Blueprint, request
from app.controllers.product_controller import get_products, add_product

bp = Blueprint('product_routes', __name__)

@bp.route('/', methods=['GET'])
def get_all_products():
    return get_products()

@bp.route('/', methods=['POST'])
def add_new_product():
    return add_product(request)