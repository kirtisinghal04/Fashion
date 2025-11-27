from flask import Blueprint, request
from app.controllers.order_controller import create_order, get_orders

bp = Blueprint('order_routes', __name__)

@bp.route('/', methods=['POST'])
def create_new_order():
    return create_order(request)

@bp.route('/', methods=['GET'])
def get_all_orders():
    return get_orders()