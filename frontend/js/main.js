/**
 * CareerPath Pro - Global JavaScript Utilities
 * API communication, auth management, toast notifications
 */

const API_BASE = 'http://localhost:5000/api';

// =============================================
// AUTH MANAGEMENT
// =============================================
const Auth = {
    getToken: () => localStorage.getItem('cp_token'),
    getUser: () => {
        const u = localStorage.getItem('cp_user');
        return u ? JSON.parse(u) : null;
    },
    setAuth: (token, user) => {
        localStorage.setItem('cp_token', token);
        localStorage.setItem('cp_user', JSON.stringify(user));
    },
    clearAuth: () => {
        localStorage.removeItem('cp_token');
        localStorage.removeItem('cp_user');
    },
    isLoggedIn: () => !!localStorage.getItem('cp_token'),
    requireAuth: () => {
        if (!Auth.isLoggedIn()) {
            window.location.href = '/frontend/pages/login.html';
            return false;
        }
        return true;
    }
};

// =============================================
// API HELPER
// =============================================
const api = {
    async request(method, endpoint, body = null) {
        const headers = { 'Content-Type': 'application/json' };
        const token = Auth.getToken();
        if (token) headers['Authorization'] = `Bearer ${token}`;

        const config = { method, headers };
        if (body) config.body = JSON.stringify(body);

        try {
            const res = await fetch(`${API_BASE}${endpoint}`, config);
            const data = await res.json();
            if (!res.ok) throw new Error(data.error || 'Something went wrong');
            return data;
        } catch (err) {
            if (err.message.includes('Failed to fetch')) {
                throw new Error('Cannot connect to server. Make sure the backend is running.');
            }
            throw err;
        }
    },

    get: (endpoint) => api.request('GET', endpoint),
    post: (endpoint, body) => api.request('POST', endpoint, body),
    put: (endpoint, body) => api.request('PUT', endpoint, body),
};

// =============================================
// TOAST NOTIFICATIONS
// =============================================
const Toast = {
    container: null,

    init() {
        if (!this.container) {
            this.container = document.createElement('div');
            this.container.className = 'toast-container';
            document.body.appendChild(this.container);
        }
    },

    show(message, type = 'info', duration = 4000) {
        this.init();
        const icons = { success: '✅', error: '❌', info: 'ℹ️' };
        const toast = document.createElement('div');
        toast.className = `toast toast-${type}`;
        toast.innerHTML = `<span>${icons[type]}</span><span>${message}</span>`;
        this.container.appendChild(toast);

        setTimeout(() => {
            toast.style.opacity = '0';
            toast.style.transform = 'translateX(30px)';
            toast.style.transition = 'all 0.3s ease';
            setTimeout(() => toast.remove(), 300);
        }, duration);
    },

    success: (msg) => Toast.show(msg, 'success'),
    error: (msg) => Toast.show(msg, 'error'),
    info: (msg) => Toast.show(msg, 'info'),
};

// =============================================
// LOADING STATE
// =============================================
const Loading = {
    show(text = 'Loading...') {
        let overlay = document.getElementById('loading-overlay');
        if (!overlay) {
            overlay = document.createElement('div');
            overlay.id = 'loading-overlay';
            overlay.className = 'loading-overlay';
            overlay.innerHTML = `
        <div class="spinner spinner-lg"></div>
        <p style="color: var(--text-secondary); font-size: 0.9rem;">${text}</p>
      `;
            document.body.appendChild(overlay);
        }
    },
    hide() {
        const overlay = document.getElementById('loading-overlay');
        if (overlay) overlay.remove();
    }
};

// =============================================
// NAVBAR UTILITIES
// =============================================
function renderNavbar(activePage = '') {
    const isLoggedIn = Auth.isLoggedIn();
    const user = Auth.getUser();
    const basePath = getBasePath();

    const navEl = document.getElementById('navbar');
    if (!navEl) return;

    navEl.innerHTML = `
    <div class="container">
      <div class="navbar-inner">
        <a href="${basePath}index.html" class="navbar-brand">
          <div class="brand-icon">🧭</div>
          CareerPath Pro
        </a>
        <ul class="navbar-nav">
          <li><a href="${basePath}index.html" ${activePage === 'home' ? 'class="active"' : ''}>Home</a></li>
          ${isLoggedIn ? `
            <li><a href="${basePath}pages/dashboard.html" ${activePage === 'dashboard' ? 'class="active"' : ''}>Dashboard</a></li>
            <li><a href="${basePath}pages/test.html" ${activePage === 'test' ? 'class="active"' : ''}>Aptitude Test</a></li>
            <li><a href="${basePath}pages/careers.html" ${activePage === 'careers' ? 'class="active"' : ''}>Careers</a></li>
          ` : ''}
        </ul>
        <div class="navbar-actions">
          ${isLoggedIn ? `
            <span style="color: var(--text-secondary); font-size: 0.85rem;">Hi, ${user?.name?.split(' ')[0] || 'User'} 👋</span>
            <button class="btn btn-secondary btn-sm" onclick="logout()">Logout</button>
          ` : `
            <a href="${basePath}pages/login.html" class="btn btn-secondary btn-sm">Login</a>
            <a href="${basePath}pages/register.html" class="btn btn-primary btn-sm">Get Started</a>
          `}
        </div>
      </div>
    </div>
  `;

    // Scroll effect
    window.addEventListener('scroll', () => {
        navEl.classList.toggle('scrolled', window.scrollY > 20);
    });
}

function getBasePath() {
    const path = window.location.pathname;
    if (path.includes('/pages/')) return '../';
    return '';
}

function logout() {
    Auth.clearAuth();
    Toast.success('Logged out successfully');
    setTimeout(() => { window.location.href = getBasePath() + 'index.html'; }, 1000);
}

// =============================================
// UTILITY FUNCTIONS
// =============================================
function scoreColor(pct) {
    if (pct >= 80) return 'var(--secondary)';
    if (pct >= 60) return 'var(--accent-orange)';
    if (pct >= 40) return 'var(--primary-light)';
    return 'var(--accent)';
}

function scoreLabel(pct) {
    if (pct >= 80) return 'Excellent';
    if (pct >= 60) return 'Good';
    if (pct >= 40) return 'Average';
    return 'Needs Improvement';
}

function formatDate(dateStr) {
    return new Date(dateStr).toLocaleDateString('en-IN', {
        day: 'numeric', month: 'short', year: 'numeric'
    });
}

function careerIcon(icon) {
    const icons = {
        'code': '💻', 'chart-bar': '📊', 'heart': '🏥', 'cog': '⚙️',
        'flask': '🧪', 'calculator': '🧮', 'trending-up': '📈',
        'bullhorn': '📢', 'briefcase': '💼', 'users': '👥',
        'palette': '🎨', 'newspaper': '📰', 'scale': '⚖️',
        'brain': '🧠', 'video': '🎬'
    };
    return icons[icon] || '💼';
}
