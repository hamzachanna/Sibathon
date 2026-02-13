import datetime
import os
from functools import wraps
from typing import Optional, Tuple

import bcrypt
import jwt
from flask import current_app, request, jsonify, g

from backend.app import db
from backend.app.models.user import User


def hash_password(password: str) -> str:
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode("utf-8"), salt)
    return hashed.decode("utf-8")


def verify_password(password: str, password_hash: str) -> bool:
    try:
        return bcrypt.checkpw(password.encode("utf-8"), password_hash.encode("utf-8"))
    except ValueError:
        return False


def _get_jwt_settings():
    secret = current_app.config.get("JWT_SECRET_KEY") or os.environ.get("JWT_SECRET_KEY")
    algorithm = current_app.config.get("JWT_ALGORITHM", "HS256")
    expires_delta: datetime.timedelta = current_app.config.get(
        "JWT_ACCESS_TOKEN_EXPIRES", datetime.timedelta(hours=12)
    )
    return secret, algorithm, expires_delta


def create_access_token(user: User) -> str:
    secret, algorithm, expires_delta = _get_jwt_settings()
    now = datetime.datetime.utcnow()
    payload = {
        "sub": str(user.id),
        "email": user.email,
        "role": user.role,
        "iat": now,
        "exp": now + expires_delta,
    }
    token = jwt.encode(payload, secret, algorithm=algorithm)
    if isinstance(token, bytes):
        token = token.decode("utf-8")
    return token


def decode_token(token: str) -> Optional[dict]:
    secret, algorithm, _ = _get_jwt_settings()
    try:
        return jwt.decode(token, secret, algorithms=[algorithm])
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None


def _extract_token_from_header() -> Tuple[Optional[str], Optional[str]]:
    auth_header = request.headers.get("Authorization", "")
    if not auth_header:
        return None, "Missing Authorization header"

    parts = auth_header.split()
    if len(parts) != 2 or parts[0].lower() != "bearer":
        return None, "Invalid Authorization header format. Use Bearer <token>."

    return parts[1], None


def jwt_required(role: Optional[str] = None):
    """Decorator to protect routes with JWT auth and optional role check."""

    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            token, error = _extract_token_from_header()
            if error:
                return jsonify({"message": error}), 401

            payload = decode_token(token)
            if not payload:
                return jsonify({"message": "Invalid or expired token"}), 401

            user = User.query.get(payload.get("sub"))
            if not user:
                return jsonify({"message": "User not found"}), 404

            if role and user.role != role:
                return jsonify({"message": "Forbidden: insufficient permissions"}), 403

            # Attach user to request context
            g.current_user = user
            return fn(*args, **kwargs)

        return wrapper

    return decorator


def get_or_create_admin(email: str, password: str) -> User:
    """Utility for seeding: ensure there is at least one admin."""
    admin = User.query.filter_by(email=email).first()
    if admin:
        return admin
    admin = User(email=email, password_hash=hash_password(password), role="admin")
    db.session.add(admin)
    db.session.commit()
    return admin

