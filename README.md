# SympTracker - AI Health Risk & Disease Surveillance Web App

A production-ready hackathon MVP for health risk assessment and disease surveillance, focused on Pakistan's healthcare needs.

## 🚀 Features

### User Features
- **Symptom Checker**: Comprehensive form to input health symptoms and demographics
- **AI Risk Scoring**: Rule-based engine calculating risk scores for:
  - Tuberculosis (TB)
  - Dengue Fever
  - Malaria
  - Diabetes
  - Heart Disease
- **Personalized Advice**: Next-step recommendations based on risk levels
- **User Dashboard**: View latest assessments and risk trends over time
- **Health Chatbot**: Interactive assistant for health queries

### Admin Features
- **User Management**: View all registered users
- **Submission Analytics**: Browse all symptom submissions with pagination
- **Statistics Dashboard**: 
  - Total users and submissions
  - High-risk case counts by disease
  - City-wise distribution analysis
  - Flagged high-risk cases
- **Data Visualization**: Charts and graphs for disease distribution

## 🛠️ Technology Stack

### Backend
- **Framework**: Python Flask
- **Database**: PostgreSQL with SQLAlchemy ORM
- **Authentication**: JWT (Flask-JWT-Extended)
- **Security**: bcrypt password hashing
- **API**: RESTful architecture

### Frontend
- **Framework**: React 18
- **Routing**: React Router v6
- **HTTP Client**: Axios
- **Charts**: Recharts
- **Styling**: Custom CSS with medical theme

## 📁 Project Structure

```
Sibathon/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── models/
│   │   │   └── models.py          # User, Symptom, ChatLog models
│   │   ├── routes/
│   │   │   ├── auth.py             # Authentication endpoints
│   │   │   ├── symptoms.py         # Symptom submission
│   │   │   ├── dashboard.py        # User dashboard
│   │   │   ├── admin.py            # Admin endpoints
│   │   │   └── chatbot.py          # Chatbot API
│   │   ├── services/
│   │   │   └── risk_engine.py      # AI risk scoring engine
│   │   └── auth/
│   │       ├── utils.py            # Password hashing
│   │       └── decorators.py       # Admin authorization
│   ├── config.py
│   ├── run.py
│   ├── seed_data.py
│   └── requirements.txt
│
└── frontend/
    ├── public/
    │   └── index.html
    ├── src/
    │   ├── components/
    │   │   ├── ProtectedRoute.js
    │   │   └── RiskCard.js
    │   ├── context/
    │   │   └── AuthContext.js
    │   ├── pages/
    │   │   ├── Login.js
    │   │   ├── Register.js
    │   │   ├── SymptomForm.js
    │   │   ├── UserDashboard.js
    │   │   ├── AdminDashboard.js
    │   │   └── Chatbot.js
    │   ├── services/
    │   │   ├── api.js
    │   │   └── apiService.js
    │   ├── App.js
    │   └── index.js
    ├── package.json
    └── .env
```

## 🔧 Setup Instructions

### Prerequisites
- Python 3.8+
- Node.js 14+ and npm
- PostgreSQL 12+

### Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   # source venv/bin/activate  # Linux/Mac
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up PostgreSQL database**
   - Create a database named `symptracker`
   - Update connection string in `.env` file

5. **Configure environment variables**
   - Copy `.env.example` to `.env`
   - Update the following:
     ```
     DATABASE_URL=postgresql://username:password@localhost:5432/symptracker
     JWT_SECRET_KEY=your-secret-key-change-in-production
     ```

6. **Initialize database and seed data**
   ```bash
   python seed_data.py
   ```

7. **Run the backend server**
   ```bash
   python run.py
   ```
   Backend will run on `http://localhost:5000`

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Configure environment**
   - `.env` file is already created with:
     ```
     REACT_APP_API_URL=http://localhost:5000
     ```

4. **Run the frontend**
   ```bash
   npm start
   ```
   Frontend will run on `http://localhost:3000`

## 👤 Demo Credentials

### Admin Account
- **Email**: admin@symptracker.com
- **Password**: admin123

### User Accounts
- **Email**: user1@example.com
- **Password**: password123
- (Also: user2@example.com, user3@example.com, ali@example.com, fatima@example.com)

## 📡 API Endpoints

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login user

### Symptoms
- `POST /symptoms/submit` - Submit symptom data
- `GET /symptoms/history` - Get user's submission history

### Dashboard
- `GET /dashboard/user` - Get user dashboard data

### Admin (Requires admin role)
- `GET /admin/users` - Get all users
- `GET /admin/submissions` - Get all submissions (paginated)
- `GET /admin/stats` - Get aggregated statistics

### Chatbot
- `POST /chatbot/message` - Send message to chatbot

## 🎯 Key Features Explained

### AI Risk Scoring Engine
The rule-based scoring engine (`risk_engine.py`) uses:
- **Weighted symptom analysis**: Each symptom has a specific weight for each disease
- **Pakistan-specific logic**: 
  - High TB prevalence factor
  - City-based dengue/malaria risk (urban vs rural)
  - Seasonal considerations
- **Age and history factors**: Adjusts risk based on demographics and medical history
- **Risk levels**: Low (<30%), Medium (30-60%), High (>60%)

### Security Features
- JWT-based authentication
- bcrypt password hashing
- Role-based access control
- Input validation on all endpoints
- Protected routes on frontend

### Data Visualization
- **User Dashboard**: Line charts showing risk trends over time
- **Admin Dashboard**: 
  - Pie chart for disease distribution
  - Tables for city-wise analysis
  - High-risk case flagging

## 🏥 Health Chatbot

The chatbot provides information on:
- Symptoms (fever, cough, fatigue, weight loss)
- Diseases (TB, dengue, malaria, diabetes, heart disease)
- Prevention tips
- When to see a doctor

Uses keyword-based intent matching for quick responses.

## 🎨 UI/UX Features

- **Medical Theme**: Professional color scheme with gradients
- **Responsive Design**: Works on desktop and mobile
- **Color-Coded Risks**: 
  - 🔴 Red for High risk
  - 🟡 Yellow for Medium risk
  - 🟢 Green for Low risk
- **Interactive Charts**: Hover tooltips and legends
- **Smooth Animations**: Transitions and hover effects

## 🚀 Production Deployment Notes

1. **Environment Variables**: Update all secrets and database URLs
2. **Database**: Set up production PostgreSQL instance
3. **CORS**: Configure allowed origins in Flask
4. **Build Frontend**: Run `npm run build` and serve static files
5. **HTTPS**: Enable SSL/TLS certificates
6. **Rate Limiting**: Add rate limiting to API endpoints
7. **Monitoring**: Set up logging and error tracking

## 📝 Future Enhancements

- Machine learning model integration
- SMS/Email notifications for high-risk cases
- Multi-language support (Urdu, Punjabi, Sindhi)
- Mobile app (React Native)
- Integration with health ministry databases
- Geolocation-based risk mapping
- Telemedicine consultation booking

## 📄 License

This project was created for hackathon purposes. Use and modify as needed.

## 👥 Support

For issues or questions, please contact the development team.

---

**Built with ❤️ for improving healthcare in Pakistan**
