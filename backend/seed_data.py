"""
Seed data script for SympTracker
Creates demo users and sample symptom submissions
"""
from app import create_app, db
from app.models.models import User, Symptom
from app.auth.utils import hash_password
from datetime import datetime, timedelta
import random

def seed_database():
    app = create_app()
    
    with app.app_context():
        # Clear existing data
        print("Clearing existing data...")
        Symptom.query.delete()
        User.query.delete()
        db.session.commit()
        
        # Create admin user
        print("Creating admin user...")
        admin = User(
            email='admin@symptracker.com',
            password_hash=hash_password('admin123'),
            role='admin'
        )
        db.session.add(admin)
        
        # Create demo users
        print("Creating demo users...")
        demo_users = [
            {'email': 'user1@example.com', 'password': 'password123'},
            {'email': 'user2@example.com', 'password': 'password123'},
            {'email': 'user3@example.com', 'password': 'password123'},
            {'email': 'ali@example.com', 'password': 'password123'},
            {'email': 'fatima@example.com', 'password': 'password123'}
        ]
        
        users = []
        for user_data in demo_users:
            user = User(
                email=user_data['email'],
                password_hash=hash_password(user_data['password']),
                role='user'
            )
            db.session.add(user)
            users.append(user)
        
        db.session.commit()
        
        # Create sample symptom submissions
        print("Creating sample symptom submissions...")
        cities = ['Karachi', 'Lahore', 'Islamabad', 'Rawalpindi', 'Peshawar', 'Quetta', 'Multan', 'Faisalabad']
        genders = ['Male', 'Female']
        
        # Create submissions for each user
        for user in users:
            num_submissions = random.randint(2, 5)
            
            for i in range(num_submissions):
                # Random symptom data
                age = random.randint(18, 70)
                gender = random.choice(genders)
                city = random.choice(cities)
                fever_days = random.randint(0, 10)
                cough_duration = random.randint(0, 20)
                weight_loss = random.choice([True, False])
                fatigue = random.choice([True, False])
                travel_history = random.choice([True, False])
                mosquito_exposure = random.choice([True, False])
                diabetes_history = random.choice([True, False])
                heart_history = random.choice([True, False])
                
                # Calculate some basic risk scores (simplified for demo)
                risk_tb = min(1.0, (cough_duration / 30.0) + (0.2 if weight_loss else 0) + (fever_days / 20.0))
                risk_dengue = min(1.0, (fever_days / 10.0) + (0.3 if mosquito_exposure else 0))
                risk_malaria = min(1.0, (fever_days / 10.0) + (0.25 if mosquito_exposure else 0) + (0.2 if travel_history else 0))
                risk_diabetes = min(1.0, (0.4 if diabetes_history else 0) + (age / 150.0) + (0.15 if fatigue else 0))
                risk_heart = min(1.0, (0.4 if heart_history else 0) + (age / 120.0) + (0.15 if fatigue else 0))
                
                # Create submission with timestamp in the past
                days_ago = random.randint(0, 30)
                created_at = datetime.utcnow() - timedelta(days=days_ago)
                
                symptom = Symptom(
                    user_id=user.id,
                    age=age,
                    gender=gender,
                    city=city,
                    fever_days=fever_days,
                    cough_duration=cough_duration,
                    weight_loss=weight_loss,
                    fatigue=fatigue,
                    travel_history=travel_history,
                    mosquito_exposure=mosquito_exposure,
                    diabetes_history=diabetes_history,
                    heart_history=heart_history,
                    risk_tb=risk_tb,
                    risk_dengue=risk_dengue,
                    risk_malaria=risk_malaria,
                    risk_diabetes=risk_diabetes,
                    risk_heart=risk_heart,
                    created_at=created_at
                )
                db.session.add(symptom)
        
        db.session.commit()
        
        print("\n=== Seed Data Created Successfully ===")
        print(f"Admin user: admin@symptracker.com / admin123")
        print(f"Demo users: user1@example.com, user2@example.com, etc. / password123")
        print(f"Total users: {User.query.count()}")
        print(f"Total symptom submissions: {Symptom.query.count()}")
        print("======================================\n")

if __name__ == '__main__':
    seed_database()
