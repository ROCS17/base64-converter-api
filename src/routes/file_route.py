from flask import Blueprint, request, jsonify
from src.utils.auth import api_key_required
from src.services.file_service import convert_file_to_base64

PREFIX = "file"
file_bp = Blueprint("file", __name__)


@file_bp.route(f"/{PREFIX}/convert-to-base64", methods=["POST"])
@api_key_required
def convert_to_base64():

    try:
        data = request.get_json()

        if not data or "url_file" not in data:
            return jsonify({"error": "Falta el campo 'url_file' en el JSON"}), 400

        url_file = data["url_file"]

        result = convert_file_to_base64(url_file)

        return jsonify(result), 200

    except Exception as e:
        return jsonify(result), 400
