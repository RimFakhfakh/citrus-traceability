from functools import wraps
from flask import request, jsonify

# Example API keys for pilot stakeholders
AUTHORIZED_KEYS = {
    "farmer_key_123": "farmer",
    "storage_key_456": "storage_manager",
    "auditor_key_789": "auditor"
}


def authenticate_request(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        api_key = request.headers.get("X-API-KEY")

        if not api_key or api_key not in AUTHORIZED_KEYS:
            return jsonify({"error": "Unauthorized"}), 401

        request.user_role = AUTHORIZED_KEYS[api_key]
        return f(*args, **kwargs)

    return decorated
