from datetime import datetime

from backend.app import db


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(255), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(50), default="user", nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    symptoms = db.relationship("SymptomSubmission", back_populates="user", lazy="dynamic")
    chat_logs = db.relationship("ChatLog", back_populates="user", lazy="dynamic")

    def is_admin(self) -> bool:
        return self.role == "admin"

