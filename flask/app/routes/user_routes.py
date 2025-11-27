from flask import Blueprint, request
from app.controllers.user_controller import register_user, login_user

bp = Blueprint('user_routes', __name__)

@bp.route('/register', methods=['POST'])
def register():
    return register_user(request)

@bp.route('/login', methods=['POST'])
def login():
    return login_user(request)