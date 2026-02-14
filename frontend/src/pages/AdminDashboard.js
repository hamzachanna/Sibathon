import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { adminService } from '../services/apiService';
import { useAuth } from '../context/AuthContext';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts';
import './Dashboard.css';

export const AdminDashboard = () => {
    const [stats, setStats] = useState(null);
    const [submissions, setSubmissions] = useState([]);
    const [users, setUsers] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState('');
    const { logout } = useAuth();
    const navigate = useNavigate();

    useEffect(() => {
        loadAdminData();
    }, []);

    const loadAdminData = async () => {
        try {
            const [statsData, submissionsData, usersData] = await Promise.all([
                adminService.getStats(),
                adminService.getSubmissions(1, 20),
                adminService.getUsers()
            ]);
            setStats(statsData);
            setSubmissions(submissionsData.submissions);
            setUsers(usersData.users);
        } catch (err) {
            setError('Failed to load admin data');
        } finally {
            setLoading(false);
        }
    };

    const handleLogout = () => {
        logout();
        navigate('/login');
    };

    if (loading) {
        return <div className="loading-container">Loading admin dashboard...</div>;
    }

    if (error) {
        return <div className="error-container">{error}</div>;
    }

    const diseaseData = stats?.high_risk_counts ? [
        { name: 'TB', value: stats.high_risk_counts.tb },
        { name: 'Dengue', value: stats.high_risk_counts.dengue },
        { name: 'Malaria', value: stats.high_risk_counts.malaria },
        { name: 'Diabetes', value: stats.high_risk_counts.diabetes },
        { name: 'Heart', value: stats.high_risk_counts.heart }
    ] : [];

    const COLORS = ['#8884d8', '#82ca9d', '#ffc658', '#ff7c7c', '#a28dff'];

    return (
        <div className="dashboard-container">
            <nav className="dashboard-nav admin-nav">
                <div className="nav-brand">
                    <h2>SympTracker Admin</h2>
                </div>
                <div className="nav-menu">
                    <button onClick={handleLogout} className="nav-btn-logout">Logout</button>
                </div>
            </nav>

            <div className="dashboard-content">
                <div className="dashboard-header">
                    <h1>Admin Dashboard</h1>
                </div>

                <div className="stats-grid">
                    <div className="stat-card">
                        <h3>Total Users</h3>
                        <p className="stat-value">{stats?.total_users || 0}</p>
                    </div>
                    <div className="stat-card">
                        <h3>Total Submissions</h3>
                        <p className="stat-value">{stats?.total_submissions || 0}</p>
                    </div>
                    <div className="stat-card">
                        <h3>High-Risk TB Cases</h3>
                        <p className="stat-value danger">{stats?.high_risk_counts?.tb || 0}</p>
                    </div>
                    <div className="stat-card">
                        <h3>High-Risk Dengue Cases</h3>
                        <p className="stat-value danger">{stats?.high_risk_counts?.dengue || 0}</p>
                    </div>
                </div>

                <div className="section">
                    <h2>High-Risk Disease Distribution</h2>
                    <div className="chart-container">
                        <ResponsiveContainer width="100%" height={300}>
                            <PieChart>
                                <Pie
                                    data={diseaseData}
                                    cx="50%"
                                    cy="50%"
                                    labelLine={false}
                                    label={({ name, value }) => `${name}: ${value}`}
                                    outerRadius={100}
                                    fill="#8884d8"
                                    dataKey="value"
                                >
                                    {diseaseData.map((entry, index) => (
                                        <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                                    ))}
                                </Pie>
                                <Tooltip />
                            </PieChart>
                        </ResponsiveContainer>
                    </div>
                </div>

                <div className="section">
                    <h2>City-wise Distribution</h2>
                    <div className="table-container">
                        <table className="data-table">
                            <thead>
                                <tr>
                                    <th>City</th>
                                    <th>Submissions</th>
                                    <th>Avg TB Risk</th>
                                    <th>Avg Dengue Risk</th>
                                    <th>Avg Malaria Risk</th>
                                </tr>
                            </thead>
                            <tbody>
                                {stats?.city_distribution?.map((city, index) => (
                                    <tr key={index}>
                                        <td>{city.city}</td>
                                        <td>{city.submissions}</td>
                                        <td>{(city.avg_tb_risk * 100).toFixed(1)}%</td>
                                        <td>{(city.avg_dengue_risk * 100).toFixed(1)}%</td>
                                        <td>{(city.avg_malaria_risk * 100).toFixed(1)}%</td>
                                    </tr>
                                ))}
                            </tbody>
                        </table>
                    </div>
                </div>

                <div className="section">
                    <h2>Flagged High-Risk Cases</h2>
                    <div className="table-container">
                        <table className="data-table">
                            <thead>
                                <tr>
                                    <th>ID</th>
                                    <th>User ID</th>
                                    <th>City</th>
                                    <th>Age</th>
                                    <th>Date</th>
                                    <th>High Risks</th>
                                </tr>
                            </thead>
                            <tbody>
                                {stats?.flagged_high_risk_cases?.slice(0, 10).map((case_item) => (
                                    <tr key={case_item.id} className="high-risk-row">
                                        <td>{case_item.id}</td>
                                        <td>{case_item.user_id}</td>
                                        <td>{case_item.city}</td>
                                        <td>{case_item.age}</td>
                                        <td>{new Date(case_item.created_at).toLocaleDateString()}</td>
                                        <td>
                                            {Object.entries(case_item.high_risks)
                                                .filter(([_, value]) => value !== null)
                                                .map(([disease, _]) => disease.toUpperCase())
                                                .join(', ')}
                                        </td>
                                    </tr>
                                ))}
                            </tbody>
                        </table>
                    </div>
                </div>

                <div className="section">
                    <h2>Recent Users</h2>
                    <div className="table-container">
                        <table className="data-table">
                            <thead>
                                <tr>
                                    <th>ID</th>
                                    <th>Email</th>
                                    <th>Role</th>
                                    <th>Created At</th>
                                </tr>
                            </thead>
                            <tbody>
                                {users.slice(0, 10).map((user) => (
                                    <tr key={user.id}>
                                        <td>{user.id}</td>
                                        <td>{user.email}</td>
                                        <td><span className={`role-badge ${user.role}`}>{user.role}</span></td>
                                        <td>{new Date(user.created_at).toLocaleDateString()}</td>
                                    </tr>
                                ))}
                            </tbody>
                        </table>
                    </div>
                </div>
            </div>
        </div>
    );
};
