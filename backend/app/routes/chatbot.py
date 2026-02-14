from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models.models import ChatLog

bp = Blueprint('chatbot', __name__, url_prefix='/chatbot')

class HealthChatbot:
    """Simple rule-based health chatbot"""
    
    RESPONSES = {
        'greeting': [
            'Hello! I\'m your health assistant. How can I help you today?',
            'Hi there! I can help you with information about symptoms, diseases, and prevention. What would you like to know?'
        ],
        'symptoms': {
            'fever': 'Fever can be a sign of many conditions including dengue, malaria, TB, or common infections. If fever persists for more than 3 days or is very high (>103°F), please consult a doctor immediately.',
            'cough': 'Persistent cough lasting more than 2 weeks could indicate TB, especially if accompanied by weight loss or night sweats. Please get a medical evaluation.',
            'fatigue': 'Chronic fatigue can be related to many conditions including diabetes, heart disease, or infections. If it persists, consult a healthcare provider.',
            'weight_loss': 'Unexplained weight loss can be a sign of TB, diabetes, or other serious conditions. Medical evaluation is recommended.'
        },
        'diseases': {
            'tb': 'Tuberculosis (TB) is a bacterial infection that primarily affects the lungs. Common symptoms include persistent cough (>2 weeks), fever, night sweats, and weight loss. TB is curable with proper treatment. In Pakistan, free TB treatment is available at government facilities.',
            'dengue': 'Dengue is a mosquito-borne viral infection common in Pakistan, especially during monsoon season. Symptoms include high fever, severe headache, pain behind eyes, joint/muscle pain, and rash. Seek immediate medical care if you suspect dengue.',
            'malaria': 'Malaria is caused by parasites transmitted through mosquito bites. Symptoms include fever, chills, sweating, headache, and fatigue. Early diagnosis and treatment are crucial. Use mosquito nets and repellents for prevention.',
            'diabetes': 'Diabetes is a chronic condition affecting blood sugar regulation. Symptoms include increased thirst, frequent urination, fatigue, and blurred vision. It can be managed with lifestyle changes and medication.',
            'heart': 'Heart disease includes various conditions affecting the heart. Risk factors include high blood pressure, diabetes, smoking, and family history. Regular check-ups and healthy lifestyle are important for prevention.'
        },
        'prevention': {
            'mosquito': 'To prevent mosquito-borne diseases: Use mosquito nets while sleeping, apply repellent, wear long sleeves/pants, eliminate standing water around your home, and use screens on windows.',
            'tb': 'TB prevention: Ensure good ventilation, avoid close contact with TB patients, complete BCG vaccination, maintain good nutrition, and seek early treatment if symptoms appear.',
            'general': 'General health tips: Maintain a balanced diet, exercise regularly, get adequate sleep, stay hydrated, avoid smoking, limit alcohol, manage stress, and get regular health check-ups.'
        },
        'doctor': {
            'when': 'You should see a doctor if: Fever lasts more than 3 days, persistent cough for 2+ weeks, unexplained weight loss, severe fatigue, difficulty breathing, chest pain, or any symptoms that worry you.',
            'emergency': 'Seek immediate medical care for: High fever with severe headache, difficulty breathing, chest pain, severe bleeding, loss of consciousness, or severe dehydration.'
        },
        'default': 'I can help you with information about symptoms (fever, cough, fatigue), diseases (TB, dengue, malaria, diabetes, heart disease), prevention tips, and when to see a doctor. What would you like to know?'
    }
    
    @staticmethod
    def get_intent(message):
        """Simple keyword-based intent detection"""
        message_lower = message.lower()
        
        # Greetings
        if any(word in message_lower for word in ['hello', 'hi', 'hey', 'greetings']):
            return 'greeting'
        
        # Database query (Meta)
        if 'database' in message_lower and ('using' in message_lower or 'which' in message_lower):
            return 'meta_database'
        
        # Blood Pressure logic
        if 'blood pressure' in message_lower or 'bp ' in message_lower or 'bp' == message_lower:
            import re
            # Try to extract numbers like 120/80 or just 140
            bp_match = re.search(r'(\d{2,3})[/\s]*(\d{2,3})?', message_lower)
            if bp_match:
                systolic = int(bp_match.group(1))
                diastolic = int(bp_match.group(2)) if bp_match.group(2) else None
                
                if systolic > 180 or (diastolic and diastolic > 120):
                    return ('bp', 'crisis')
                elif systolic >= 140 or (diastolic and diastolic >= 90):
                    return ('bp', 'high')
                elif systolic < 90 or (diastolic and diastolic < 60):
                    return ('bp', 'low')
                else:
                    return ('bp', 'normal')
            return ('bp', 'general')

        # Heart Rate logic
        if 'heart rate' in message_lower or 'pulse' in message_lower:
            return ('heart_rate', 'general')
            
        # BMI/Weight logic
        if 'bmi' in message_lower or 'body mass' in message_lower:
            return ('bmi', 'general')

        # Symptoms
        if 'fever' in message_lower:
            return ('symptom', 'fever')
        if 'cough' in message_lower:
            return ('symptom', 'cough')
        if 'fatigue' in message_lower or 'tired' in message_lower or 'weakness' in message_lower:
            return ('symptom', 'fatigue')
        if 'weight loss' in message_lower or 'losing weight' in message_lower:
            return ('symptom', 'weight_loss')
        
        # Diseases
        if any(word in message_lower for word in ['tb', 'tuberculosis']):
            return ('disease', 'tb')
        if 'dengue' in message_lower:
            return ('disease', 'dengue')
        if 'malaria' in message_lower:
            return ('disease', 'malaria')
        if 'diabetes' in message_lower or 'sugar' in message_lower:
            return ('disease', 'diabetes')
        if 'heart' in message_lower or 'cardiac' in message_lower:
            return ('disease', 'heart')
        
        # Prevention
        if any(word in message_lower for word in ['prevent', 'prevention', 'avoid', 'protect']):
            if 'mosquito' in message_lower:
                return ('prevention', 'mosquito')
            elif 'tb' in message_lower:
                return ('prevention', 'tb')
            else:
                return ('prevention', 'general')
        
        # Doctor consultation
        if any(word in message_lower for word in ['doctor', 'hospital', 'clinic', 'medical']):
            if any(word in message_lower for word in ['emergency', 'urgent', 'immediate']):
                return ('doctor', 'emergency')
            else:
                return ('doctor', 'when')
        
        return 'default'
    
    @staticmethod
    def get_response(message):
        """Get chatbot response based on message"""
        intent = HealthChatbot.get_intent(message)
        
        if intent == 'greeting':
            return HealthChatbot.RESPONSES['greeting'][0]
        elif intent == 'meta_database':
            return "I am currently using **SQLite** for this demonstration to make it easy to run locally without setup. However, my code is production-ready and configured to switch to **PostgreSQL** simply by changing the environment variables!"
        elif isinstance(intent, tuple):
            category, subcategory = intent
            # Handle BP separately or add to RESPONSES
            if category == 'bp':
                if subcategory == 'crisis':
                    return "⚠️ **HYPERTENSIVE CRISIS!** Your blood pressure is dangerously high. Please seek emergency medical attention IMMEDIATELY."
                elif subcategory == 'high':
                    return "Your blood pressure appears to be **high (Hypertension)**. Access risk factors include diet, lack of exercise, and stress. Please consult a doctor for a proper management plan."
                elif subcategory == 'low':
                    return "Your blood pressure appears to be **low (Hypotension)**. Symptoms may include dizziness or fainting. Stay hydrated and consult a doctor if symptoms persist."
                elif subcategory == 'normal':
                    return "✅ Your blood pressure is within the **normal range**. Keep up the healthy lifestyle!"
                else:
                    return "Blood pressure is the force of blood against your artery walls. Normal BP is around 120/80. High BP (Hypertension) is a major risk factor for heart disease. Do you have a specific reading to check?"
            
            if category == 'heart_rate':
                return "A normal resting heart rate for adults ranges from 60 to 100 beats per minute. Athletes may have lower rates. If your rate is consistently high (Tachycardia) or low (Bradycardia) with symptoms, consult a cardiologist."
                
            if category == 'bmi':
                return "Body Mass Index (BMI) is a measure of body fat based on height and weight. \n• Underweight: < 18.5\n• Normal: 18.5 – 24.9\n• Overweight: 25 – 29.9\n• Obese: 30+. \nYou can use our symptom tracker to calculate yours!"

            if category == 'symptom':
                return HealthChatbot.RESPONSES['symptoms'].get(subcategory, HealthChatbot.RESPONSES['default'])
            elif category == 'disease':
                return HealthChatbot.RESPONSES['diseases'].get(subcategory, HealthChatbot.RESPONSES['default'])
            elif category == 'prevention':
                return HealthChatbot.RESPONSES['prevention'].get(subcategory, HealthChatbot.RESPONSES['default'])
            elif category == 'doctor':
                return HealthChatbot.RESPONSES['doctor'].get(subcategory, HealthChatbot.RESPONSES['default'])
        
        return HealthChatbot.RESPONSES['default']

@bp.route('/message', methods=['POST'])
def chat_message():
    """Handle chatbot messages"""
    try:
        data = request.get_json()
        
        if not data or not data.get('message'):
            return jsonify({'error': 'Message is required'}), 400
        
        message = data['message'].strip()
        
        if not message:
            return jsonify({'error': 'Message cannot be empty'}), 400
        
        # Get user_id if authenticated (optional for chatbot)
        user_id = None
        try:
            from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity
            verify_jwt_in_request(optional=True)
            user_id = get_jwt_identity()
        except:
            pass
        
        # Get chatbot response
        response = HealthChatbot.get_response(message)
        
        # Log the conversation
        chat_log = ChatLog(
            user_id=user_id,
            message=message,
            response=response
        )
        db.session.add(chat_log)
        db.session.commit()
        
        return jsonify({
            'message': message,
            'response': response
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500
