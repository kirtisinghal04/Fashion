from flask import request, jsonify

def auth_required(f):
    def wrapper(*args, **kwargs):
        token = request.headers.get('Authorization')
        if not token:
            return jsonify({'success': False, 'message': 'Unauthorized'}), 401
        # Add token validation logic here
        return f(*args, **kwargs)
    return wrapper