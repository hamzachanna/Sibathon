from app import db
from datetime import datetime

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), default='user')  # 'user' or 'admin'
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    symptoms = db.relationship('Symptom', backref='user', lazy=True)
    chat_logs = db.relationship('ChatLog', backref='user', lazy=True)
    
    def to_dict(self):
        return {
            'id': self.id,
            'email': self.email,
            'role': self.role,
            'created_at': self.created_at.isoformat()
        }


class Symptom(db.Model):
    __tablename__ = 'symptoms'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    # Demographics
    age = db.Column(db.Integer, nullable=False)
    gender = db.Column(db.String(20), nullable=False)
    city = db.Column(db.String(100), nullable=False)
    
    # Symptoms
    fever_days = db.Column(db.Integer, default=0)
    cough_duration = db.Column(db.Integer, default=0)
    weight_loss = db.Column(db.Boolean, default=False)
    fatigue = db.Column(db.Boolean, default=False)
    travel_history = db.Column(db.Boolean, default=False)
    mosquito_exposure = db.Column(db.Boolean, default=False)
    diabetes_history = db.Column(db.Boolean, default=False)
    heart_history = db.Column(db.Boolean, default=False)
    
    # Lifestyle and Habits (NEW)
    smoking_status = db.Column(db.String(20), default='never')  # never, former, current
    exercise_frequency = db.Column(db.String(20), default='none')  # none, rare, moderate, regular
    diet_quality = db.Column(db.String(20), default='average')  # poor, average, good
    sleep_hours = db.Column(db.Integer, default=7)  # hours per night
    alcohol_consumption = db.Column(db.String(20), default='none')  # none, occasional, moderate, heavy
    bmi = db.Column(db.Float, default=0.0)  # Body Mass Index
    chronic_conditions = db.Column(db.String(200), default='')  # comma-separated list
    
    # Risk scores
    risk_tb = db.Column(db.Float, default=0.0)
    risk_dengue = db.Column(db.Float, default=0.0)
    risk_malaria = db.Column(db.Float, default=0.0)
    risk_diabetes = db.Column(db.Float, default=0.0)
    risk_heart = db.Column(db.Float, default=0.0)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'age': self.age,
            'gender': self.gender,
            'city': self.city,
            'fever_days': self.fever_days,
            'cough_duration': self.cough_duration,
            'weight_loss': self.weight_loss,
            'fatigue': self.fatigue,
            'travel_history': self.travel_history,
            'mosquito_exposure': self.mosquito_exposure,
            'diabetes_history': self.diabetes_history,
            'heart_history': self.heart_history,
            'smoking_status': self.smoking_status,
            'exercise_frequency': self.exercise_frequency,
            'diet_quality': self.diet_quality,
            'sleep_hours': self.sleep_hours,
            'alcohol_consumption': self.alcohol_consumption,
            'bmi': self.bmi,
            'chronic_conditions': self.chronic_conditions,
            'risk_tb': self.risk_tb,
            'risk_dengue': self.risk_dengue,
            'risk_malaria': self.risk_malaria,
            'risk_diabetes': self.risk_diabetes,
            'risk_heart': self.risk_heart,
            'created_at': self.created_at.isoformat()
        }


class ChatLog(db.Model):
    __tablename__ = 'chat_logs'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    message = db.Column(db.Text, nullable=False)
    response = db.Column(db.Text, nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'message': self.message,
            'response': self.response,
            'timestamp': self.timestamp.isoformat()
        }
