# 🏏 Krikbuzz – Real-Time Cricket Hub

A real-time, interactive cricket match centre built with React and FastAPI. Krikbuzz provides live match scores, ball-by-ball commentary, AI-powered predictions, user authentication, and a leaderboard.

## 🌐 Project Links

| Resource | Link |
|---|---|
| GitHub Repository | [Krikbuzz-Realtime-Cricket-Hub](https://github.com/bommepallipadmalatha/Krikbuzz-Realtime-Cricket-Hub) |
| Frontend Website (Local) | [http://localhost:5173/](http://localhost:5173/) |
| Backend API (Local) | [http://127.0.0.1:8000/](http://127.0.0.1:8000/) |
| Swagger API Documentation | [Open Swagger Docs](http://127.0.0.1:8000/docs) |
| ReDoc API Documentation | [Open ReDoc](http://127.0.0.1:8000/redoc) |
| API Health Check | [Check API Status](http://127.0.0.1:8000/api/health) |

> **Note:** Localhost links work only when the application is running on your computer. Public deployment links will be added after deployment.

## ✨ Features

- Real-time cricket match score updates.
- Ball-by-ball live commentary.
- WebSocket-based live communication.
- User registration and login.
- Secure password hashing and JWT authentication.
- Admin match management.
- Live match pause and resume controls.
- Cricket over predictions.
- Prediction scoring system.
- Dynamic leaderboard.
- Multiple users and fan accounts.
- PostgreSQL and SQLite database support.
- REST API with interactive Swagger documentation.

## 🛠️ Technology Stack

### Frontend
- React.js
- JavaScript
- HTML5
- CSS3
- Vite

### Backend
- Python
- FastAPI
- SQLAlchemy
- Uvicorn
- WebSockets
- PyJWT
- Argon2 password hashing

### Database
- SQLite (local development)
- PostgreSQL (production configuration)

### Development Tools
- Visual Studio Code
- Git and GitHub
- PowerShell
- Postman / Swagger UI

## 📁 Project Structure

```text
Krikbuzz-Realtime-Cricket-Hub/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── database/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   ├── websockets/
│   │   └── main.py
│   │
│   ├── requirements.txt
│   └── venv/
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   └── ...
│   ├── package.json
│   └── index.html
│
├── tests/
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites

Install the following:

- Python 3.12+
- Node.js and npm
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/bommepallipadmalatha/Krikbuzz-Realtime-Cricket-Hub.git
cd Krikbuzz-Realtime-Cricket-Hub
```

### 2. Set Up the Backend

Open PowerShell:

```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 3. Start the Backend Server

```powershell
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

Backend URL:

http://127.0.0.1:8000/

### 4. Start the Frontend

Open another PowerShell terminal:

```powershell
cd frontend
npm install
npm run dev
```

Frontend URL:

http://localhost:5173/

## 🔗 Application and API URLs

| Service | URL |
|---|---|
| Frontend | http://localhost:5173/ |
| Backend | http://127.0.0.1:8000/ |
| Swagger UI | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |
| Health API | http://127.0.0.1:8000/api/health |
| WebSocket | ws://127.0.0.1:8000/ws?matchId=demo2&since=0 |

## 🧪 Testing

The project has been tested for:

- Backend Python compilation.
- Frontend production build.
- API health check.
- User authentication.
- Admin match controls.
- Live match simulation.
- WebSocket score updates.
- Prediction submission.
- Leaderboard score updates.
- Multiple fan account interactions.

Build the frontend:

```powershell
cd frontend
npm.cmd run build
```

Compile-check the backend:

```powershell
cd ..
.\backend\venv\Scripts\python.exe -m compileall .\backend\app
```

## 🔐 Security

- Passwords are hashed using Argon2.
- JWT authentication protects secured endpoints.
- Admin-only operations use role-based authorization.
- Environment variables are used for production configuration.
- Sensitive environment files and local databases are excluded from Git.

Never commit passwords, JWT secrets, database credentials, or `.env` files.

## 🚀 Deployment

Deployment is planned.

The production architecture is intended to include:

- React frontend hosting.
- FastAPI backend hosting.
- PostgreSQL cloud database.
- Production environment variables.
- Secure HTTPS and WebSocket connections.

Public deployment URLs will be added here after deployment is completed and verified.

## 👩‍💻 Developer

**Bommepalli Sri Harika Padma Latha**

- GitHub: [bommepallipadmalatha](https://github.com/bommepallipadmalatha)
- LinkedIn: [LinkedIn Profile](https://linkedin.com/in/bommepalli-sri-harika-padmalatha)

---

⭐ If you find this project interesting, consider giving the repository a star!

**Krikbuzz – Bringing Cricket Closer to Every Fan.**
