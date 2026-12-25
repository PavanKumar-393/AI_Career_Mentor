# AI Career Mentor 🚀

An AI-powered personalized career guidance and learning platform designed to help aspiring technology professionals identify suitable career paths, assess their skills, follow structured learning roadmaps, and improve their technical knowledge with an AI mentor.

🌐 **Live Demo:** https://ai-career-mentor-omega.vercel.app/

🖥️ **Backend API:** https://ai-career-mentor-backend.onrender.com/

📂 **GitHub Repository:** https://github.com/PavanKumar-393/AI_Career_Mentor

---

## 📌 Project Overview

AI Career Mentor is a full-stack web application that provides personalized career guidance and structured learning support for students, fresh graduates, and aspiring technology professionals.

Users can explore different software and IT career paths, evaluate their technical skills, receive career-specific learning roadmaps, track learning progress, and interact with an AI-powered mentor.

The platform combines a React frontend, Django REST Framework backend, MySQL-compatible database, and Groq AI integration to deliver an interactive learning experience.

## ✨ Key Features

### 1. User Authentication and Profile Management
- User registration and login.
- JWT-based authentication.
- User profile management.
- Personalized learning preferences.
- Technical skills and proficiency tracking.
- Target career role and experience-level configuration.

### 2. Career Guidance and Roadmaps
- Explore different software and IT career paths.
- Identify career options based on technical interests and skills.
- Access structured, career-specific learning roadmaps.
- Follow learning recommendations based on career goals.

### 3. Skill Assessment
- Technical skill assessments.
- Interactive assessment questions.
- Answer evaluation and performance feedback.
- Identify strengths and areas for improvement.

### 4. AI-Powered Mentor
- Interactive AI career guidance using Groq.
- Ask technical and career-related questions.
- Receive learning explanations and recommendations.
- Persistent conversation history.
- User-specific conversation access.

### 5. Personalized Learning
- Structured technical lessons.
- Track lesson completion.
- Monitor learning progress.
- Organize learning activities around career goals.

### 6. Dashboard and Progress Tracking
- Personalized learning dashboard.
- Learning progress indicators.
- Completed lesson tracking.
- Current learning streak.
- Technical skill overview.

### 7. User Interface
- Responsive React-based interface.
- Light and dark themes.
- Interactive navigation.
- Markdown-supported AI responses.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Frontend | React.js 19, Vite |
| Backend | Python, Django 5.2 |
| API | Django REST Framework |
| Database | MySQL / TiDB Cloud |
| AI Integration | Groq API |
| AI Model | Llama 3.3 70B Versatile |
| Authentication | SimpleJWT |
| Styling | CSS |
| UI Icons | Lucide React |
| Animations | Framer Motion |
| API Communication | HTTP / REST |
| Frontend Deployment | Vercel |
| Backend Deployment | Render |
| Database Hosting | TiDB Cloud |

---

## 🏗️ Project Architecture

The application follows a frontend-backend architecture.

```text
                  AI CAREER MENTOR
                         |
             +-----------+-----------+
             |                       |
        React Frontend          Django Backend
             |                       |
          Vercel               Django REST API
                                     |
                 +-------------------+------------------+
                 |                   |                  |
              Accounts            Careers             Learning
                 |                   |                  |
          Authentication      Career Guidance      Lessons &
          User Profiles        Assessments          Progress
                                     |
                                  Mentor
                                     |
                              Groq AI Integration
                                     |
                               MySQL / TiDB
```

## 📁 Project Structure

```text
AI_Career_Mentor/
│
├── backend/
│   ├── accounts/
│   │   ├── migrations/
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   └── urls.py
│   │
│   ├── careers/
│   │   ├── management/
│   │   ├── migrations/
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── services.py
│   │   ├── views.py
│   │   └── urls.py
│   │
│   ├── learning/
│   │   ├── management/
│   │   ├── migrations/
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   └── urls.py
│   │
│   ├── mentor/
│   │   ├── migrations/
│   │   ├── ai_service.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   └── urls.py
│   │
│   ├── config/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── asgi.py
│   │   └── wsgi.py
│   │
│   ├── manage.py
│   └── requirements.txt
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── assets/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── Auth.jsx
│   │   ├── CareerRoadmap.jsx
│   │   ├── Learning.jsx
│   │   ├── Mentor.jsx
│   │   ├── Profile.jsx
│   │   ├── SkillAssessment.jsx
│   │   ├── api.js
│   │   ├── index.css
│   │   └── main.jsx
│   │
│   ├── package.json
│   └── vite.config.js
│
└── .gitignore
```

---

## ⚙️ Local Installation and Setup

### Prerequisites

Make sure you have the following installed:

- Python 3.11 or later
- Node.js and npm
- MySQL-compatible database
- Git
- Groq API key

### 1. Clone the Repository

```bash
git clone https://github.com/PavanKumar-393/AI_Career_Mentor.git

cd AI_Career_Mentor
```

### 2. Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file inside the backend directory.

Add your configuration using the variable names expected by `backend/config/settings.py`.

Example configuration:

```env
SECRET_KEY=your_django_secret_key
DEBUG=True
GROQ_API_KEY=your_groq_api_key

DB_NAME=your_database_name
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_HOST=your_database_host
DB_PORT=4000
```

**Important:** These are example variable names. Match them with the actual names configured in your Django settings. Add any required database SSL or certificate settings for your database provider.

Never commit your actual `.env` file, API keys, database credentials, or Django secret key to GitHub.

### 4. Database Migration

Run the database migrations:

```bash
python manage.py migrate
```

Create an administrator account if required:

```bash
python manage.py createsuperuser
```

### 5. Start the Backend Server

```bash
python manage.py runserver
```

Backend development server:

```text
http://127.0.0.1:8000/
```

### 6. Frontend Setup

Open a new terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Configure the frontend API URL using the environment variable expected by the frontend configuration.

Example:

```env
VITE_API_URL=http://127.0.0.1:8000/api
```

Start the frontend development server:

```bash
npm run dev
```

Frontend development server:

```text
http://localhost:5173/
```

---

## 🔐 Security

The application includes security-related features such as:

- JWT-based authentication.
- Authenticated API access.
- User-specific profile and learning data.
- User-specific AI Mentor conversation access.
- Environment-based configuration for sensitive credentials.
- CORS configuration for frontend-backend communication.

AI Mentor conversations are associated with authenticated users and protected by backend authorization.

---

## 🚀 Deployment

The application is deployed using the following services:

| Component | Platform |
|---|---|
| Frontend | Vercel |
| Backend | Render |
| Database | TiDB Cloud |
| AI Service | Groq API |
| Source Code | GitHub |

**Live Application:** https://ai-career-mentor-omega.vercel.app/

**Backend:** https://ai-career-mentor-backend.onrender.com/

---

## 🎯 Project Objectives

- Make technology career guidance more accessible.
- Help aspiring developers understand their technical strengths.
- Provide structured learning paths for different IT careers.
- Support continuous learning through AI-powered assistance.
- Help users monitor their learning progress.

## 🔮 Future Enhancements

- More advanced adaptive learning recommendations.
- Additional career-specific assessment modules.
- Expanded technical question banks.
- More detailed skill analytics.
- Additional learning resources and integrations.

---

## 👨‍💻 Developer

**Pavan Kumar**

Aspiring Python Full Stack Developer

- GitHub: [PavanKumar-393](https://github.com/PavanKumar-393)
- Project Repository: [AI Career Mentor](https://github.com/PavanKumar-393/AI_Career_Mentor)

---

⭐ If you find this project useful, consider giving the repository a star!

**AI Career Mentor — Learn Smarter. Build Skills. Grow Your Career.**
