"""
Quick test script to debug API issues
"""
import requests
import json

API_URL = "http://localhost:5000"

print("=" * 50)
print("Testing SympTracker API")
print("=" * 50)

# Test 1: Login
print("\n1. Testing Login...")
login_data = {
    "email": "admin@symptracker.com",
    "password": "admin123"
}
response = requests.post(f"{API_URL}/auth/login", json=login_data)
print(f"Status: {response.status_code}")
print(f"Response: {json.dumps(response.json(), indent=2)}")

if response.status_code == 200:
    token = response.json()['access_token']
    print(f"✅ Login successful! Token: {token[:20]}...")
    
    # Test 2: Submit Symptoms
    print("\n2. Testing Symptom Submission...")
    symptom_data = {
        "age": 35,
        "gender": "Male",
        "city": "Karachi",
        "fever_days": 5,
        "cough_duration": 10,
        "weight_loss": False,
        "fatigue": True,
        "travel_history": False,
        "mosquito_exposure": True,
        "diabetes_history": False,
        "heart_history": False
    }
    
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.post(f"{API_URL}/symptoms/submit", json=symptom_data, headers=headers)
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    # Test 3: Chatbot
    print("\n3. Testing Chatbot...")
    chat_data = {"message": "What are symptoms of dengue?"}
    response = requests.post(f"{API_URL}/chatbot/message", json=chat_data)
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    # Test 4: Admin Stats
    print("\n4. Testing Admin Stats...")
    response = requests.get(f"{API_URL}/admin/stats", headers=headers)
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")

else:
    print("❌ Login failed!")

print("\n" + "=" * 50)
