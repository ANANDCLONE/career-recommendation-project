    # CareerPath Pro 🧭

A full-stack career guidance platform for students — built with **Flask (Python)**, **MySQL**, and **Vanilla HTML/CSS/JS**.

---

## 📁 Project Structure

```
careerpath/
├── backend/           # Flask API
│   ├── app.py         # App factory & entry point
│   ├── db.py          # MySQL connection helper
│   ├── .env           # Environment variables (DB, JWT secrets)
│   ├── requirements.txt
│   └── routes/
│       ├── auth.py          # /register, /login, /profile
│       ├── questions.py     # /aptitude-questions, /submit-test
│       ├── recommendations.py  # /recommendations (scoring algorithm)
│       ├── careers.py       # /careers, /select-career, /my-careers
│       └── skills.py        # /skill-gap, /skill-resources
├── db/
│   ├── schema.sql     # All table definitions
│   └── seed.sql       # Sample data (questions, careers, skills, resources)
└── frontend/
    ├── index.html         # Landing page
    ├── css/
    │   └── style.css      # Complete design system (dark theme)
    ├── js/
    │   └── main.js        # API helper, Auth, Toast, Navbar utilities
    └── pages/
        ├── login.html     # Login page
        ├── register.html  # Registration page
        ├── dashboard.html # User dashboard
        ├── test.html      # Aptitude test
        ├── careers.html   # Career explorer + recommendations
        └── skills.html    # Skill resources browser
```

---

## 🚀 Setup Instructions

### 1. Database Setup

1. Open MySQL and run:
```sql
SOURCE path/to/careerpath/db/schema.sql;
SOURCE path/to/careerpath/db/seed.sql;
```

### 2. Backend Setup

```bash
cd backend
pip install -r requirements.txt
```

Edit `.env` with your MySQL credentials:
```
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password_here
DB_NAME=careerpath_db
SECRET_KEY=careerpath_super_secret_key_2024
JWT_SECRET_KEY=careerpath_jwt_secret_2024
```

Start the server:
```bash
python app.py
```
The API will be running at `http://localhost:5000`

### 3. Frontend Setup

Open `frontend/index.html` in your browser directly, or serve with any HTTP server:
```bash
# Using Python
cd frontend
python -m http.server 3000
# Then open http://localhost:3000
```

---

## 🔌 API Endpoints

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | `/api/register` | No | Register new user |
| POST | `/api/login` | No | Login & get JWT token |
| GET | `/api/profile` | Yes | Get user profile |
| GET | `/api/aptitude-questions` | Yes | Get 10 questions |
| POST | `/api/submit-test` | Yes | Submit test answers |
| GET | `/api/test-history` | Yes | Get past test results |
| GET | `/api/recommendations` | Yes | Get career recommendations |
| GET | `/api/careers` | No | List all careers |
| POST | `/api/select-career` | Yes | Save a career |
| GET | `/api/my-careers` | Yes | Get user's saved careers |
| GET | `/api/skill-gap` | Yes | Get skill gap for a career |
| GET | `/api/skill-resources` | No | Get learning resources |

---

## 🎨 Features

- 🌙 **Dark theme** UI with glassmorphism and animations
- 🔐 **JWT Authentication** with bcrypt password hashing
- 🧠 **Aptitude Test** with 30+ questions across 3 streams
- 🎯 **Recommendation Engine** based on category-wise scoring
- 📊 **Dashboard** with animated score circles and progress bars
- 🔍 **Skill Gap Analysis** per career path
- 📚 **Learning Resources** from Coursera, YouTube, Khan Academy & more
- ⭐ **Save Careers** to your personal list

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python 3, Flask, Flask-JWT-Extended, Flask-Bcrypt |
| Database | MySQL (via PyMySQL) |
| Frontend | HTML5, CSS3 (custom design system), Vanilla JS |
| Auth | JWT tokens + bcrypt |
| Fonts | Google Fonts (Inter + Outfit) |
