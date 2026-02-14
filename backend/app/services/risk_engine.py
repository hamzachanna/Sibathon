"""
AI Risk Scoring Engine for SympTracker
Rule-based scoring system for Pakistan-specific health risks
"""

class RiskScoringEngine:
    """
    Modular risk scoring engine with weighted symptom rules
    Scores range from 0.0 to 1.0 (0-100%)
    """
    
    # Weight configurations for each disease
    TB_WEIGHTS = {
        'cough_duration': 0.25,
        'weight_loss': 0.20,
        'fever_days': 0.20,
        'fatigue': 0.15,
        'age_factor': 0.10,
        'pakistan_prevalence': 0.10
    }
    
    DENGUE_WEIGHTS = {
        'fever_days': 0.30,
        'mosquito_exposure': 0.25,
        'city_risk': 0.20,
        'fatigue': 0.15,
        'season_factor': 0.10
    }
    
    MALARIA_WEIGHTS = {
        'fever_days': 0.30,
        'mosquito_exposure': 0.25,
        'travel_history': 0.20,
        'fatigue': 0.15,
        'city_risk': 0.10
    }
    
    DIABETES_WEIGHTS = {
        'diabetes_history': 0.40,
        'age_factor': 0.25,
        'fatigue': 0.20,
        'weight_loss': 0.15
    }
    
    HEART_WEIGHTS = {
        'heart_history': 0.40,
        'age_factor': 0.30,
        'fatigue': 0.20,
        'diabetes_history': 0.10
    }
    
    # High-risk cities for vector-borne diseases in Pakistan
    HIGH_RISK_CITIES = ['karachi', 'lahore', 'islamabad', 'rawalpindi', 'peshawar', 'quetta']
    
    @staticmethod
    def calculate_tb_risk(data):
        """Calculate TB risk score"""
        score = 0.0
        
        # Cough duration (longer = higher risk)
        if data['cough_duration'] >= 14:
            score += RiskScoringEngine.TB_WEIGHTS['cough_duration'] * 1.0
        elif data['cough_duration'] >= 7:
            score += RiskScoringEngine.TB_WEIGHTS['cough_duration'] * 0.6
        elif data['cough_duration'] > 0:
            score += RiskScoringEngine.TB_WEIGHTS['cough_duration'] * 0.3
        
        # Weight loss
        if data['weight_loss']:
            score += RiskScoringEngine.TB_WEIGHTS['weight_loss']
        
        # Fever duration
        if data['fever_days'] >= 14:
            score += RiskScoringEngine.TB_WEIGHTS['fever_days'] * 1.0
        elif data['fever_days'] >= 7:
            score += RiskScoringEngine.TB_WEIGHTS['fever_days'] * 0.6
        elif data['fever_days'] > 0:
            score += RiskScoringEngine.TB_WEIGHTS['fever_days'] * 0.3
        
        # Fatigue
        if data['fatigue']:
            score += RiskScoringEngine.TB_WEIGHTS['fatigue']
        
        # Age factor (higher risk for elderly and young)
        age = data['age']
        if age < 5 or age > 60:
            score += RiskScoringEngine.TB_WEIGHTS['age_factor'] * 0.8
        elif age < 15 or age > 50:
            score += RiskScoringEngine.TB_WEIGHTS['age_factor'] * 0.5
        
        # Pakistan has high TB prevalence
        score += RiskScoringEngine.TB_WEIGHTS['pakistan_prevalence'] * 0.7
        
        return min(score, 1.0)
    
    @staticmethod
    def calculate_dengue_risk(data):
        """Calculate Dengue risk score"""
        score = 0.0
        
        # Fever (dengue typically causes high fever)
        if data['fever_days'] >= 3:
            score += RiskScoringEngine.DENGUE_WEIGHTS['fever_days'] * 1.0
        elif data['fever_days'] > 0:
            score += RiskScoringEngine.DENGUE_WEIGHTS['fever_days'] * 0.5
        
        # Mosquito exposure
        if data['mosquito_exposure']:
            score += RiskScoringEngine.DENGUE_WEIGHTS['mosquito_exposure']
        
        # City risk (urban areas with standing water)
        city = data['city'].lower()
        if any(high_risk in city for high_risk in RiskScoringEngine.HIGH_RISK_CITIES):
            score += RiskScoringEngine.DENGUE_WEIGHTS['city_risk'] * 0.9
        else:
            score += RiskScoringEngine.DENGUE_WEIGHTS['city_risk'] * 0.4
        
        # Fatigue
        if data['fatigue']:
            score += RiskScoringEngine.DENGUE_WEIGHTS['fatigue']
        
        # Season factor (dengue peaks in monsoon - assume moderate risk year-round)
        score += RiskScoringEngine.DENGUE_WEIGHTS['season_factor'] * 0.6
        
        return min(score, 1.0)
    
    @staticmethod
    def calculate_malaria_risk(data):
        """Calculate Malaria risk score"""
        score = 0.0
        
        # Fever
        if data['fever_days'] >= 2:
            score += RiskScoringEngine.MALARIA_WEIGHTS['fever_days'] * 1.0
        elif data['fever_days'] > 0:
            score += RiskScoringEngine.MALARIA_WEIGHTS['fever_days'] * 0.5
        
        # Mosquito exposure
        if data['mosquito_exposure']:
            score += RiskScoringEngine.MALARIA_WEIGHTS['mosquito_exposure']
        
        # Travel history (rural/endemic areas)
        if data['travel_history']:
            score += RiskScoringEngine.MALARIA_WEIGHTS['travel_history']
        
        # Fatigue
        if data['fatigue']:
            score += RiskScoringEngine.MALARIA_WEIGHTS['fatigue']
        
        # City risk (lower in major cities, higher in rural)
        city = data['city'].lower()
        if any(high_risk in city for high_risk in RiskScoringEngine.HIGH_RISK_CITIES):
            score += RiskScoringEngine.MALARIA_WEIGHTS['city_risk'] * 0.3
        else:
            score += RiskScoringEngine.MALARIA_WEIGHTS['city_risk'] * 0.7
        
        return min(score, 1.0)
    
    @staticmethod
    def calculate_diabetes_risk(data):
        """Calculate Diabetes risk score"""
        score = 0.0
        
        # Family/personal history
        if data['diabetes_history']:
            score += RiskScoringEngine.DIABETES_WEIGHTS['diabetes_history']
        
        # Age factor
        age = data['age']
        if age > 45:
            score += RiskScoringEngine.DIABETES_WEIGHTS['age_factor'] * 1.0
        elif age > 30:
            score += RiskScoringEngine.DIABETES_WEIGHTS['age_factor'] * 0.6
        elif age > 18:
            score += RiskScoringEngine.DIABETES_WEIGHTS['age_factor'] * 0.3
        
        # Fatigue
        if data['fatigue']:
            score += RiskScoringEngine.DIABETES_WEIGHTS['fatigue']
        
        # Weight loss (can indicate uncontrolled diabetes)
        if data['weight_loss']:
            score += RiskScoringEngine.DIABETES_WEIGHTS['weight_loss']
        
        return min(score, 1.0)
    
    @staticmethod
    def calculate_heart_risk(data):
        """Calculate Heart Disease risk score"""
        score = 0.0
        
        # Family/personal history
        if data['heart_history']:
            score += RiskScoringEngine.HEART_WEIGHTS['heart_history']
        
        # Age factor
        age = data['age']
        if age > 60:
            score += RiskScoringEngine.HEART_WEIGHTS['age_factor'] * 1.0
        elif age > 45:
            score += RiskScoringEngine.HEART_WEIGHTS['age_factor'] * 0.7
        elif age > 30:
            score += RiskScoringEngine.HEART_WEIGHTS['age_factor'] * 0.4
        
        # Fatigue
        if data['fatigue']:
            score += RiskScoringEngine.HEART_WEIGHTS['fatigue']
        
        # Diabetes history (risk factor for heart disease)
        if data['diabetes_history']:
            score += RiskScoringEngine.HEART_WEIGHTS['diabetes_history']
        
        return min(score, 1.0)
    
    @staticmethod
    def calculate_all_risks(symptom_data):
        """Calculate all disease risks and return scores with risk levels"""
        risks = {
            'tb': RiskScoringEngine.calculate_tb_risk(symptom_data),
            'dengue': RiskScoringEngine.calculate_dengue_risk(symptom_data),
            'malaria': RiskScoringEngine.calculate_malaria_risk(symptom_data),
            'diabetes': RiskScoringEngine.calculate_diabetes_risk(symptom_data),
            'heart': RiskScoringEngine.calculate_heart_risk(symptom_data)
        }
        
        return risks
    
    @staticmethod
    def get_risk_level(score):
        """Convert score to risk level"""
        if score >= 0.6:
            return 'High'
        elif score >= 0.3:
            return 'Medium'
        else:
            return 'Low'
    
    @staticmethod
    def get_advice(disease, risk_level):
        """Get next-step advice based on disease and risk level"""
        advice_map = {
            'tb': {
                'High': 'Immediate medical attention recommended. Visit a TB clinic for sputum test and chest X-ray. TB is curable with proper treatment.',
                'Medium': 'Consult a doctor soon. Get a TB screening test. Monitor symptoms closely.',
                'Low': 'Monitor symptoms. If cough persists for more than 2 weeks, consult a doctor.'
            },
            'dengue': {
                'High': 'Seek immediate medical care. Dengue can be serious. Get a blood test (NS1 antigen, platelet count). Stay hydrated.',
                'Medium': 'Consult a doctor. Get tested for dengue. Rest and drink plenty of fluids. Avoid mosquito bites.',
                'Low': 'Monitor symptoms. Use mosquito repellent. If fever worsens, consult a doctor.'
            },
            'malaria': {
                'High': 'Visit a doctor immediately for malaria testing (blood smear/RDT). Early treatment is crucial.',
                'Medium': 'Consult a doctor for malaria screening. Take preventive measures against mosquitoes.',
                'Low': 'Use mosquito nets and repellent. If fever develops, get tested for malaria.'
            },
            'diabetes': {
                'High': 'Schedule a diabetes screening (fasting blood sugar, HbA1c). Lifestyle modifications recommended.',
                'Medium': 'Consider diabetes screening. Maintain healthy diet and exercise regularly.',
                'Low': 'Maintain healthy lifestyle. Regular check-ups recommended if family history exists.'
            },
            'heart': {
                'High': 'Consult a cardiologist. Get ECG and cardiac evaluation. Monitor blood pressure and cholesterol.',
                'Medium': 'Schedule a general health check-up. Monitor cardiovascular risk factors.',
                'Low': 'Maintain heart-healthy lifestyle. Regular exercise and balanced diet recommended.'
            }
        }
        
        return advice_map.get(disease, {}).get(risk_level, 'Consult a healthcare professional for proper evaluation.')
