import api from './api';

export const authService = {
    register: async (email, password, role = 'user') => {
        const response = await api.post('/auth/register', { email, password, role });
        if (response.data.access_token) {
            localStorage.setItem('token', response.data.access_token);
            localStorage.setItem('user', JSON.stringify(response.data.user));
        }
        return response.data;
    },

    login: async (email, password) => {
        const response = await api.post('/auth/login', { email, password });
        if (response.data.access_token) {
            localStorage.setItem('token', response.data.access_token);
            localStorage.setItem('user', JSON.stringify(response.data.user));
        }
        return response.data;
    },

    logout: () => {
        localStorage.removeItem('token');
        localStorage.removeItem('user');
    },

    getCurrentUser: () => {
        const userStr = localStorage.getItem('user');
        return userStr ? JSON.parse(userStr) : null;
    },

    isAuthenticated: () => {
        return !!localStorage.getItem('token');
    }
};

export const symptomService = {
    submit: async (symptomData) => {
        const response = await api.post('/symptoms/submit', symptomData);
        return response.data;
    },

    getHistory: async () => {
        const response = await api.get('/symptoms/history');
        return response.data;
    }
};

export const dashboardService = {
    getUserDashboard: async () => {
        const response = await api.get('/dashboard/user');
        return response.data;
    }
};

export const adminService = {
    getUsers: async () => {
        const response = await api.get('/admin/users');
        return response.data;
    },

    getSubmissions: async (page = 1, perPage = 50) => {
        const response = await api.get(`/admin/submissions?page=${page}&per_page=${perPage}`);
        return response.data;
    },

    getStats: async () => {
        const response = await api.get('/admin/stats');
        return response.data;
    }
};

export const chatbotService = {
    sendMessage: async (message) => {
        const response = await api.post('/chatbot/message', { message });
        return response.data;
    }
};
