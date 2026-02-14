from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.models import Symptom, User
from app.services.risk_engine import RiskScoringEngine
from sqlalchemy import func

bp = Blueprint('dashboard', __name__, url_prefix='/dashboard')

@bp.route('/user', methods=['GET'])
@jwt_required()
def get_user_dashboard():
    """Get user dashboard data"""
    try:
        user_id = int(get_jwt_identity())  # Convert string back to int
        
        # Get latest submission
        latest = Symptom.query.filter_by(user_id=user_id).order_by(Symptom.created_at.desc()).first()
        
        # Get submission history
        history = Symptom.query.filter_by(user_id=user_id).order_by(Symptom.created_at.desc()).limit(10).all()
        
        # Calculate trends
        trends = []
        for symptom in history:
            trends.append({
                'date': symptom.created_at.isoformat(),
                'tb': symptom.risk_tb,
                'dengue': symptom.risk_dengue,
                'malaria': symptom.risk_malaria,
                'diabetes': symptom.risk_diabetes,
                'heart': symptom.risk_heart
            })
        
        result = {
            'latest_result': latest.to_dict() if latest else None,
            'submission_count': len(history),
            'trends': trends
        }
        
        if latest:
            result['latest_risks'] = {
                'tb': {
                    'score': round(latest.risk_tb, 3),
                    'level': RiskScoringEngine.get_risk_level(latest.risk_tb)
                },
                'dengue': {
                    'score': round(latest.risk_dengue, 3),
                    'level': RiskScoringEngine.get_risk_level(latest.risk_dengue)
                },
                'malaria': {
                    'score': round(latest.risk_malaria, 3),
                    'level': RiskScoringEngine.get_risk_level(latest.risk_malaria)
                },
                'diabetes': {
                    'score': round(latest.risk_diabetes, 3),
                    'level': RiskScoringEngine.get_risk_level(latest.risk_diabetes)
                },
                'heart': {
                    'score': round(latest.risk_heart, 3),
                    'level': RiskScoringEngine.get_risk_level(latest.risk_heart)
                }
            }
        
        return jsonify(result), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
