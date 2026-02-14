import React from 'react';
import './RiskCard.css';

export const RiskCard = ({ disease, score, level, advice }) => {
    const getColorClass = (level) => {
        switch (level) {
            case 'High':
                return 'risk-high';
            case 'Medium':
                return 'risk-medium';
            case 'Low':
                return 'risk-low';
            default:
                return '';
        }
    };

    const percentage = Math.round(score * 100);

    return (
        <div className={`risk-card ${getColorClass(level)}`}>
            <div className="risk-card-header">
                <h3>{disease}</h3>
                <span className={`risk-badge ${getColorClass(level)}`}>{level}</span>
            </div>
            <div className="risk-score">
                <div className="score-circle">
                    <span className="score-value">{percentage}%</span>
                </div>
            </div>
            {advice && (
                <div className="risk-advice">
                    <p>{advice}</p>
                </div>
            )}
        </div>
    );
};
