from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from app import db
from app.auth.decorators import admin_required
from app.models.models import User, Symptom
from app.services.risk_engine import RiskScoringEngine
from sqlalchemy import func

bp = Blueprint('admin', __name__, url_prefix='/admin')

@bp.route('/users', methods=['GET'])
@jwt_required()
@admin_required
def get_all_users():
    """Get all users (admin only)"""
    try:
        users = User.query.all()
        return jsonify({
            'users': [user.to_dict() for user in users]
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/submissions', methods=['GET'])
@jwt_required()
@admin_required
def get_all_submissions():
    """Get all symptom submissions (admin only)"""
    try:
        # Get pagination parameters
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 50, type=int)
        
        # Query with pagination
        submissions = Symptom.query.order_by(Symptom.created_at.desc()).paginate(
            page=page, per_page=per_page, error_out=False
        )
        
        # Add risk levels to each submission
        results = []
        for symptom in submissions.items:
            data = symptom.to_dict()
            data['risk_levels'] = {
                'tb': RiskScoringEngine.get_risk_level(symptom.risk_tb),
                'dengue': RiskScoringEngine.get_risk_level(symptom.risk_dengue),
                'malaria': RiskScoringEngine.get_risk_level(symptom.risk_malaria),
                'diabetes': RiskScoringEngine.get_risk_level(symptom.risk_diabetes),
                'heart': RiskScoringEngine.get_risk_level(symptom.risk_heart)
            }
            # Flag high-risk cases
            data['is_high_risk'] = any([
                symptom.risk_tb >= 0.6,
                symptom.risk_dengue >= 0.6,
                symptom.risk_malaria >= 0.6,
                symptom.risk_diabetes >= 0.6,
                symptom.risk_heart >= 0.6
            ])
            results.append(data)
        
        return jsonify({
            'submissions': results,
            'total': submissions.total,
            'page': page,
            'per_page': per_page,
            'pages': submissions.pages
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/stats', methods=['GET'])
@jwt_required()
@admin_required
def get_stats():
    """Get aggregated statistics (admin only)"""
    try:
        # Total counts
        total_users = User.query.count()
        total_submissions = Symptom.query.count()
        
        # Disease risk counts (high risk only)
        high_risk_threshold = 0.6
        
        high_risk_tb = Symptom.query.filter(Symptom.risk_tb >= high_risk_threshold).count()
        high_risk_dengue = Symptom.query.filter(Symptom.risk_dengue >= high_risk_threshold).count()
        high_risk_malaria = Symptom.query.filter(Symptom.risk_malaria >= high_risk_threshold).count()
        high_risk_diabetes = Symptom.query.filter(Symptom.risk_diabetes >= high_risk_threshold).count()
        high_risk_heart = Symptom.query.filter(Symptom.risk_heart >= high_risk_threshold).count()
        
        # City-wise distribution
        city_stats = db.session.query(
            Symptom.city,
            func.count(Symptom.id).label('count'),
            func.avg(Symptom.risk_tb).label('avg_tb'),
            func.avg(Symptom.risk_dengue).label('avg_dengue'),
            func.avg(Symptom.risk_malaria).label('avg_malaria'),
            func.avg(Symptom.risk_diabetes).label('avg_diabetes'),
            func.avg(Symptom.risk_heart).label('avg_heart')
        ).group_by(Symptom.city).all()
        
        city_distribution = []
        for city, count, avg_tb, avg_dengue, avg_malaria, avg_diabetes, avg_heart in city_stats:
            city_distribution.append({
                'city': city,
                'submissions': count,
                'avg_tb_risk': round(float(avg_tb) if avg_tb is not None else 0.0, 3),
                'avg_dengue_risk': round(float(avg_dengue) if avg_dengue is not None else 0.0, 3),
                'avg_malaria_risk': round(float(avg_malaria) if avg_malaria is not None else 0.0, 3),
                'avg_diabetes_risk': round(float(avg_diabetes) if avg_diabetes is not None else 0.0, 3),
                'avg_heart_risk': round(float(avg_heart) if avg_heart is not None else 0.0, 3)
            })
        
        # Recent high-risk cases
        high_risk_cases = Symptom.query.filter(
            (Symptom.risk_tb >= high_risk_threshold) |
            (Symptom.risk_dengue >= high_risk_threshold) |
            (Symptom.risk_malaria >= high_risk_threshold) |
            (Symptom.risk_diabetes >= high_risk_threshold) |
            (Symptom.risk_heart >= high_risk_threshold)
        ).order_by(Symptom.created_at.desc()).limit(20).all()
        
        flagged_cases = []
        for symptom in high_risk_cases:
            flagged_cases.append({
                'id': symptom.id,
                'user_id': symptom.user_id,
                'city': symptom.city,
                'age': symptom.age,
                'gender': symptom.gender,
                'created_at': symptom.created_at.isoformat(),
                'high_risks': {
                    'tb': round(symptom.risk_tb, 2) if symptom.risk_tb >= high_risk_threshold else None,
                    'dengue': round(symptom.risk_dengue, 2) if symptom.risk_dengue >= high_risk_threshold else None,
                    'malaria': round(symptom.risk_malaria, 2) if symptom.risk_malaria >= high_risk_threshold else None,
                    'diabetes': round(symptom.risk_diabetes, 2) if symptom.risk_diabetes >= high_risk_threshold else None,
                    'heart': round(symptom.risk_heart, 2) if symptom.risk_heart >= high_risk_threshold else None
                }
            })
        
        return jsonify({
            'total_users': total_users,
            'total_submissions': total_submissions,
            'high_risk_counts': {
                'tb': high_risk_tb,
                'dengue': high_risk_dengue,
                'malaria': high_risk_malaria,
                'diabetes': high_risk_diabetes,
                'heart': high_risk_heart
            },
            'city_distribution': city_distribution,
            'flagged_high_risk_cases': flagged_cases
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
