from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models.models import Symptom
from app.services.risk_engine import RiskScoringEngine

bp = Blueprint('symptoms', __name__, url_prefix='/symptoms')

@bp.route('/submit', methods=['POST'])
@jwt_required()
def submit_symptoms():
    """Submit symptom data and get risk assessment"""
    try:
        user_id = int(get_jwt_identity())  # Convert string back to int
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['age', 'gender', 'city']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'{field} is required'}), 400
        
        # Validate age
        age = int(data['age'])
        if age < 0 or age > 120:
            return jsonify({'error': 'Invalid age'}), 400
        
        # Prepare symptom data
        symptom_data = {
            'age': age,
            'gender': data['gender'],
            'city': data['city'],
            'fever_days': int(data.get('fever_days', 0)),
            'cough_duration': int(data.get('cough_duration', 0)),
            'weight_loss': bool(data.get('weight_loss', False)),
            'fatigue': bool(data.get('fatigue', False)),
            'travel_history': bool(data.get('travel_history', False)),
            'mosquito_exposure': bool(data.get('mosquito_exposure', False)),
            'diabetes_history': bool(data.get('diabetes_history', False)),
            'heart_history': bool(data.get('heart_history', False)),
            # Lifestyle and habits
            'smoking_status': data.get('smoking_status', 'never'),
            'exercise_frequency': data.get('exercise_frequency', 'none'),
            'diet_quality': data.get('diet_quality', 'average'),
            'sleep_hours': int(data.get('sleep_hours', 7)),
            'alcohol_consumption': data.get('alcohol_consumption', 'none'),
            'bmi': float(data.get('bmi', 0.0)),
            'chronic_conditions': data.get('chronic_conditions', '')
        }
        
        # Calculate risk scores
        risks = RiskScoringEngine.calculate_all_risks(symptom_data)
        
        # Create symptom record
        symptom = Symptom(
            user_id=user_id,
            age=symptom_data['age'],
            gender=symptom_data['gender'],
            city=symptom_data['city'],
            fever_days=symptom_data['fever_days'],
            cough_duration=symptom_data['cough_duration'],
            weight_loss=symptom_data['weight_loss'],
            fatigue=symptom_data['fatigue'],
            travel_history=symptom_data['travel_history'],
            mosquito_exposure=symptom_data['mosquito_exposure'],
            diabetes_history=symptom_data['diabetes_history'],
            heart_history=symptom_data['heart_history'],
            smoking_status=symptom_data['smoking_status'],
            exercise_frequency=symptom_data['exercise_frequency'],
            diet_quality=symptom_data['diet_quality'],
            sleep_hours=symptom_data['sleep_hours'],
            alcohol_consumption=symptom_data['alcohol_consumption'],
            bmi=symptom_data['bmi'],
            chronic_conditions=symptom_data['chronic_conditions'],
            risk_tb=risks['tb'],
            risk_dengue=risks['dengue'],
            risk_malaria=risks['malaria'],
            risk_diabetes=risks['diabetes'],
            risk_heart=risks['heart']
        )
        
        db.session.add(symptom)
        db.session.commit()
        
        # Prepare response with risk levels and advice
        result = {
            'submission_id': symptom.id,
            'risks': {
                'tb': {
                    'score': round(risks['tb'], 3),
                    'level': RiskScoringEngine.get_risk_level(risks['tb']),
                    'advice': RiskScoringEngine.get_advice('tb', RiskScoringEngine.get_risk_level(risks['tb']))
                },
                'dengue': {
                    'score': round(risks['dengue'], 3),
                    'level': RiskScoringEngine.get_risk_level(risks['dengue']),
                    'advice': RiskScoringEngine.get_advice('dengue', RiskScoringEngine.get_risk_level(risks['dengue']))
                },
                'malaria': {
                    'score': round(risks['malaria'], 3),
                    'level': RiskScoringEngine.get_risk_level(risks['malaria']),
                    'advice': RiskScoringEngine.get_advice('malaria', RiskScoringEngine.get_risk_level(risks['malaria']))
                },
                'diabetes': {
                    'score': round(risks['diabetes'], 3),
                    'level': RiskScoringEngine.get_risk_level(risks['diabetes']),
                    'advice': RiskScoringEngine.get_advice('diabetes', RiskScoringEngine.get_risk_level(risks['diabetes']))
                },
                'heart': {
                    'score': round(risks['heart'], 3),
                    'level': RiskScoringEngine.get_risk_level(risks['heart']),
                    'advice': RiskScoringEngine.get_advice('heart', RiskScoringEngine.get_risk_level(risks['heart']))
                }
            }
        }
        
        return jsonify(result), 201
        
    except ValueError as e:
        return jsonify({'error': 'Invalid data format'}), 400
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@bp.route('/history', methods=['GET'])
@jwt_required()
def get_history():
    """Get user's symptom submission history"""
    try:
        user_id = int(get_jwt_identity())  # Convert string back to int
        
        symptoms = Symptom.query.filter_by(user_id=user_id).order_by(Symptom.created_at.desc()).all()
        
        return jsonify({
            'history': [symptom.to_dict() for symptom in symptoms]
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
