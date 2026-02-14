import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { dashboardService } from '../services/apiService';
import { useAuth } from '../context/AuthContext';
import { RiskCard } from '../components/RiskCard';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import './Dashboard.css';

export const UserDashboard = () => {
    const [dashboardData, setDashboardData] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState('');
    const { user, logout } = useAuth();
    const navigate = useNavigate();

    useEffect(() => {
        loadDashboard();
    }, []);

    const loadDashboard = async () => {
        try {
            const data = await dashboardService.getUserDashboard();
            setDashboardData(data);
        } catch (err) {
            setError('Failed to load dashboard data');
        } finally {
            setLoading(false);
        }
    };

    const handleLogout = () => {
        logout();
        navigate('/login');
    };

    if (loading) {
        return <div className="loading-container">Loading dashboard...</div>;
    }

    if (error) {
        return <div className="error-container">{error}</div>;
    }

    return (
        <div className="dashboard-container">
            <nav className="dashboard-nav">
                <div className="nav-brand">
                    <h2>SympTracker</h2>
                </div>
                <div className="nav-menu">
                    <span className="user-email">{user?.email}</span>
                    <button onClick={() => navigate('/symptoms')} className="nav-btn">New Assessment</button>
                    <button onClick={() => navigate('/chatbot')} className="nav-btn">Health Assistant</button>
                    <button onClick={handleLogout} className="nav-btn-logout">Logout</button>
                </div>
            </nav>

            <div className="dashboard-content">
                <div className="dashboard-header">
                    <h1>Your Health Dashboard</h1>
                    <p>Total Assessments: {dashboardData?.submission_count || 0}</p>
                </div>

                {dashboardData?.latest_risks && (
                    <div className="section">
                        <h2>Latest Risk Assessment</h2>
                        <div className="risk-grid">
                            <RiskCard
                                disease="TB (Tuberculosis)"
                                score={dashboardData.latest_risks.tb.score}
                                level={dashboardData.latest_risks.tb.level}
                            />
                            <RiskCard
                                disease="Dengue Fever"
                                score={dashboardData.latest_risks.dengue.score}
                                level={dashboardData.latest_risks.dengue.level}
                            />
                            <RiskCard
                                disease="Malaria"
                                score={dashboardData.latest_risks.malaria.score}
                                level={dashboardData.latest_risks.malaria.level}
                            />
                            <RiskCard
                                disease="Diabetes"
                                score={dashboardData.latest_risks.diabetes.score}
                                level={dashboardData.latest_risks.diabetes.level}
                            />
                            <RiskCard
                                disease="Heart Disease"
                                score={dashboardData.latest_risks.heart.score}
                                level={dashboardData.latest_risks.heart.level}
                            />
                        </div>
                    </div>
                )}

                {dashboardData?.trends && dashboardData.trends.length > 0 && (
                    <div className="section">
                        <h2>Risk Trend Over Time</h2>
                        <div className="chart-container">
                            <ResponsiveContainer width="100%" height={300}>
                                <LineChart data={dashboardData.trends}>
                                    <CartesianGrid strokeDasharray="3 3" />
                                    <XAxis dataKey="date" tickFormatter={(date) => new Date(date).toLocaleDateString()} />
                                    <YAxis domain={[0, 1]} />
                                    <Tooltip labelFormatter={(date) => new Date(date).toLocaleString()} />
                                    <Legend />
                                    <Line type="monotone" dataKey="tb" stroke="#8884d8" name="TB" />
                                    <Line type="monotone" dataKey="dengue" stroke="#82ca9d" name="Dengue" />
                                    <Line type="monotone" dataKey="malaria" stroke="#ffc658" name="Malaria" />
                                    <Line type="monotone" dataKey="diabetes" stroke="#ff7c7c" name="Diabetes" />
                                    <Line type="monotone" dataKey="heart" stroke="#a28dff" name="Heart" />
                                </LineChart>
                            </ResponsiveContainer>
                        </div>
                    </div>
                )}

                {!dashboardData?.latest_result && (
                    <div className="empty-state">
                        <h3>No assessments yet</h3>
                        <p>Start by submitting your first symptom assessment</p>
                        <button onClick={() => navigate('/symptoms')} className="btn-primary">
                            Start Assessment
                        </button>
                    </div>
                )}
            </div>
        </div>
    );
};
