from flask import Blueprint, jsonify, request

from backend.app import db
from backend.app.auth.utils import create_access_token, hash_password, verify_password
from backend.app.models.user import User

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json() or {}
    email = (data.get("email") or "").strip().lower()
    password = data.get("password") or ""
    role = data.get("role") or "user"

    if not email or not password:
        return jsonify({"message": "Email and password are required"}), 400

    if User.query.filter_by(email=email).first():
        return jsonify({"message": "Email already registered"}), 400

    if role not in {"user", "admin"}:
        role = "user"

    user = User(email=email, password_hash=hash_password(password), role=role)
    db.session.add(user)
    db.session.commit()

    token = create_access_token(user)
    return (
        jsonify(
            {
                "access_token": token,
                "user": {"id": user.id, "email": user.email, "role": user.role},
            }
        ),
        201,
    )


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json() or {}
    email = (data.get("email") or "").strip().lower()
    password = data.get("password") or ""

    if not email or not password:
        return jsonify({"message": "Email and password are required"}), 400

    user = User.query.filter_by(email=email).first()
    if not user or not verify_password(password, user.password_hash):
        return jsonify({"message": "Invalid credentials"}), 401

    token = create_access_token(user)
    return jsonify(
        {
            "access_token": token,
            "user": {"id": user.id, "email": user.email, "role": user.role},
        }
    )

