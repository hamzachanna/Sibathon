import React, { useState, useRef, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { chatbotService } from '../services/apiService';
import { useAuth } from '../context/AuthContext';
import './Chatbot.css';

export const Chatbot = () => {
    const [messages, setMessages] = useState([
        { type: 'bot', text: 'Hello! I\'m your health assistant. How can I help you today?' }
    ]);
    const [input, setInput] = useState('');
    const [loading, setLoading] = useState(false);
    const { logout } = useAuth();
    const navigate = useNavigate();
    const messagesEndRef = useRef(null);

    const scrollToBottom = () => {
        messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
    };

    useEffect(() => {
        scrollToBottom();
    }, [messages]);

    const handleSubmit = async (e) => {
        e.preventDefault();
        if (!input.trim() || loading) return;

        const userMessage = input.trim();
        setInput('');
        setMessages(prev => [...prev, { type: 'user', text: userMessage }]);
        setLoading(true);

        try {
            const data = await chatbotService.sendMessage(userMessage);
            setMessages(prev => [...prev, { type: 'bot', text: data.response }]);
        } catch (err) {
            setMessages(prev => [...prev, {
                type: 'bot',
                text: 'Sorry, I encountered an error. Please try again.'
            }]);
        } finally {
            setLoading(false);
        }
    };

    const handleLogout = () => {
        logout();
        navigate('/login');
    };

    const quickQuestions = [
        'What are symptoms of dengue?',
        'How to prevent TB?',
        'When should I see a doctor?',
        'Tell me about malaria prevention'
    ];

    const handleQuickQuestion = (question) => {
        setInput(question);
    };

    return (
        <div className="chatbot-container">
            <nav className="dashboard-nav">
                <div className="nav-brand">
                    <h2>Health Assistant</h2>
                </div>
                <div className="nav-menu">
                    <button onClick={() => navigate('/dashboard')} className="nav-btn">Dashboard</button>
                    <button onClick={() => navigate('/symptoms')} className="nav-btn">New Assessment</button>
                    <button onClick={handleLogout} className="nav-btn-logout">Logout</button>
                </div>
            </nav>

            <div className="chat-content">
                <div className="chat-messages">
                    {messages.map((msg, index) => (
                        <div key={index} className={`message ${msg.type}`}>
                            <div className="message-bubble">
                                {msg.text}
                            </div>
                        </div>
                    ))}
                    {loading && (
                        <div className="message bot">
                            <div className="message-bubble typing">
                                <span></span><span></span><span></span>
                            </div>
                        </div>
                    )}
                    <div ref={messagesEndRef} />
                </div>

                <div className="quick-questions">
                    <p>Quick questions:</p>
                    <div className="quick-buttons">
                        {quickQuestions.map((q, index) => (
                            <button
                                key={index}
                                onClick={() => handleQuickQuestion(q)}
                                className="quick-btn"
                            >
                                {q}
                            </button>
                        ))}
                    </div>
                </div>

                <form onSubmit={handleSubmit} className="chat-input-form">
                    <input
                        type="text"
                        value={input}
                        onChange={(e) => setInput(e.target.value)}
                        placeholder="Ask me about symptoms, diseases, or prevention..."
                        className="chat-input"
                        disabled={loading}
                    />
                    <button type="submit" className="send-btn" disabled={loading || !input.trim()}>
                        Send
                    </button>
                </form>
            </div>
        </div>
    );
};
