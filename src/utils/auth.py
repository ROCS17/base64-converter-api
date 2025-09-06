from flask import request, jsonify
from functools import wraps
from config import Config


def api_key_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        api_key = request.headers.get("API-KEY")

        if not api_key or api_key != Config.API_KEY:
            return jsonify({"error": "Acceso no autorizado"}), 401

        return f(*args, **kwargs)

    return decorated_function
