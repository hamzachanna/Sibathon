import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { symptomService } from '../services/apiService';
import { RiskCard } from '../components/RiskCard';
import './SymptomForm.css';

export const SymptomForm = () => {
    const [formData, setFormData] = useState({
        age: '',
        gender: 'Male',
        city: '',
        fever_days: 0,
        cough_duration: 0,
        weight_loss: false,
        fatigue: false,
        travel_history: false,
        mosquito_exposure: false,
        diabetes_history: false,
        heart_history: false
    });
    const [result, setResult] = useState(null);
    const [error, setError] = useState('');
    const [loading, setLoading] = useState(false);
    const navigate = useNavigate();

    const handleChange = (e) => {
        const { name, value, type, checked } = e.target;
        setFormData(prev => ({
            ...prev,
            [name]: type === 'checkbox' ? checked : value
        }));
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        setError('');
        setLoading(true);

        try {
            const data = await symptomService.submit(formData);
            setResult(data);
        } catch (err) {
            setError(err.response?.data?.error || 'Failed to submit symptoms. Please try again.');
        } finally {
            setLoading(false);
        }
    };

    if (result) {
        return (
            <div className="symptom-container">
                <div className="result-header">
                    <h1>Your Health Risk Assessment</h1>
                    <p>Based on your symptoms, here are your risk scores:</p>
                </div>
                <div className="risk-grid">
                    <RiskCard
                        disease="TB (Tuberculosis)"
                        score={result.risks.tb.score}
                        level={result.risks.tb.level}
                        advice={result.risks.tb.advice}
                    />
                    <RiskCard
                        disease="Dengue Fever"
                        score={result.risks.dengue.score}
                        level={result.risks.dengue.level}
                        advice={result.risks.dengue.advice}
                    />
                    <RiskCard
                        disease="Malaria"
                        score={result.risks.malaria.score}
                        level={result.risks.malaria.level}
                        advice={result.risks.malaria.advice}
                    />
                    <RiskCard
                        disease="Diabetes"
                        score={result.risks.diabetes.score}
                        level={result.risks.diabetes.level}
                        advice={result.risks.diabetes.advice}
                    />
                    <RiskCard
                        disease="Heart Disease"
                        score={result.risks.heart.score}
                        level={result.risks.heart.level}
                        advice={result.risks.heart.advice}
                    />
                </div>
                <div className="result-actions">
                    <button onClick={() => setResult(null)} className="btn-secondary">
                        Submit New Assessment
                    </button>
                    <button onClick={() => navigate('/dashboard')} className="btn-primary">
                        View Dashboard
                    </button>
                </div>
            </div>
        );
    }

    return (
        <div className="symptom-container">
            <div className="symptom-card">
                <h1>Symptom Checker</h1>
                <p className="subtitle">Please provide accurate information for better risk assessment</p>

                {error && <div className="error-message">{error}</div>}

                <form onSubmit={handleSubmit} className="symptom-form">
                    <div className="form-section">
                        <h3>Personal Information</h3>
                        <div className="form-group-inline">
                            <div className="form-group">
                                <label htmlFor="age">Age *</label>
                                <input
                                    type="number"
                                    id="age"
                                    name="age"
                                    value={formData.age}
                                    onChange={handleChange}
                                    required
                                    min="0"
                                    max="120"
                                    placeholder="Enter your age"
                                />
                            </div>
                            <div className="form-group">
                                <label htmlFor="gender">Gender *</label>
                                <select
                                    id="gender"
                                    name="gender"
                                    value={formData.gender}
                                    onChange={handleChange}
                                    required
                                >
                                    <option value="Male">Male</option>
                                    <option value="Female">Female</option>
                                    <option value="Other">Other</option>
                                </select>
                            </div>
                        </div>
                        <div className="form-group">
                            <label htmlFor="city">City *</label>
                            <input
                                type="text"
                                id="city"
                                name="city"
                                value={formData.city}
                                onChange={handleChange}
                                required
                                placeholder="Enter your city"
                            />
                        </div>
                    </div>

                    <div className="form-section">
                        <h3>Symptoms</h3>
                        <div className="form-group-inline">
                            <div className="form-group">
                                <label htmlFor="fever_days">Fever Duration (days)</label>
                                <input
                                    type="number"
                                    id="fever_days"
                                    name="fever_days"
                                    value={formData.fever_days}
                                    onChange={handleChange}
                                    min="0"
                                    max="365"
                                    placeholder="0"
                                />
                            </div>
                            <div className="form-group">
                                <label htmlFor="cough_duration">Cough Duration (days)</label>
                                <input
                                    type="number"
                                    id="cough_duration"
                                    name="cough_duration"
                                    value={formData.cough_duration}
                                    onChange={handleChange}
                                    min="0"
                                    max="365"
                                    placeholder="0"
                                />
                            </div>
                        </div>
                    </div>

                    <div className="form-section">
                        <h3>Additional Symptoms & History</h3>
                        <div className="checkbox-grid">
                            <div className="checkbox-group">
                                <input
                                    type="checkbox"
                                    id="weight_loss"
                                    name="weight_loss"
                                    checked={formData.weight_loss}
                                    onChange={handleChange}
                                />
                                <label htmlFor="weight_loss">Unexplained Weight Loss</label>
                            </div>
                            <div className="checkbox-group">
                                <input
                                    type="checkbox"
                                    id="fatigue"
                                    name="fatigue"
                                    checked={formData.fatigue}
                                    onChange={handleChange}
                                />
                                <label htmlFor="fatigue">Chronic Fatigue</label>
                            </div>
                            <div className="checkbox-group">
                                <input
                                    type="checkbox"
                                    id="travel_history"
                                    name="travel_history"
                                    checked={formData.travel_history}
                                    onChange={handleChange}
                                />
                                <label htmlFor="travel_history">Recent Travel to Rural Areas</label>
                            </div>
                            <div className="checkbox-group">
                                <input
                                    type="checkbox"
                                    id="mosquito_exposure"
                                    name="mosquito_exposure"
                                    checked={formData.mosquito_exposure}
                                    onChange={handleChange}
                                />
                                <label htmlFor="mosquito_exposure">Mosquito Exposure</label>
                            </div>
                            <div className="checkbox-group">
                                <input
                                    type="checkbox"
                                    id="diabetes_history"
                                    name="diabetes_history"
                                    checked={formData.diabetes_history}
                                    onChange={handleChange}
                                />
                                <label htmlFor="diabetes_history">Diabetes History (Personal/Family)</label>
                            </div>
                            <div className="checkbox-group">
                                <input
                                    type="checkbox"
                                    id="heart_history"
                                    name="heart_history"
                                    checked={formData.heart_history}
                                    onChange={handleChange}
                                />
                                <label htmlFor="heart_history">Heart Disease History (Personal/Family)</label>
                            </div>
                        </div>
                    </div>

                    <button type="submit" className="btn-primary" disabled={loading}>
                        {loading ? 'Analyzing...' : 'Get Risk Assessment'}
                    </button>
                </form>
            </div>
        </div>
    );
};
