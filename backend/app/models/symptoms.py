from datetime import datetime

from backend.app import db


class SymptomSubmission(db.Model):
    __tablename__ = "symptoms"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False, index=True)

    age = db.Column(db.Integer, nullable=False)
    gender = db.Column(db.String(10), nullable=False)
    city = db.Column(db.String(120), nullable=False)

    fever_days = db.Column(db.Integer, nullable=True)
    cough_duration = db.Column(db.Integer, nullable=True)
    weight_loss = db.Column(db.Boolean, default=False)
    fatigue = db.Column(db.Boolean, default=False)
    travel_history = db.Column(db.Boolean, default=False)
    mosquito_exposure = db.Column(db.Boolean, default=False)
    diabetes_history = db.Column(db.Boolean, default=False)
    heart_history = db.Column(db.Boolean, default=False)

    risk_tb = db.Column(db.Float, nullable=False)
    risk_dengue = db.Column(db.Float, nullable=False)
    risk_malaria = db.Column(db.Float, nullable=False)
    risk_diabetes = db.Column(db.Float, nullable=False)
    risk_heart = db.Column(db.Float, nullable=False)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    user = db.relationship("User", back_populates="symptoms")

