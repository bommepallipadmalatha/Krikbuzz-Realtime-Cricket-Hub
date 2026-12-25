# 🏏 Krikbuzz – Real-Time Cricket Hub

**A Full-Stack Real-Time Cricket Application with Live Scores, Ball-by-Ball Commentary, Predictions and Leaderboard.**

Krikbuzz is an interactive cricket platform built using React.js, FastAPI and WebSockets. It provides real-time match updates, user authentication, match management, cricket predictions and leaderboard functionality.

## 🌐 Project & Website Links

### 1. GitHub Repository
🔗 [Explore Krikbuzz on GitHub](https://github.com/bommepallipadmalatha/Krikbuzz-Realtime-Cricket-Hub)

Explore the complete project source code, frontend, backend, database implementation and documentation.

### 2. Frontend – Cricket Dashboard
🔗 [Open Frontend Website](http://localhost:5173/)

The main user interface of Krikbuzz. It provides the live cricket dashboard, match scorecards, ball-by-ball commentary, prediction interface and leaderboard.

### 3. Backend – FastAPI Server
🔗 [Open Backend API](http://127.0.0.1:8000/)

The backend service responsible for application logic, authentication, match operations, predictions and database communication.

### 4. Swagger – Interactive API Documentation
🔗 [Explore Swagger API Docs](http://127.0.0.1:8000/docs)

Explore available API endpoints, view request and response formats, and test API operations interactively.

### 5. ReDoc – API Reference
🔗 [Explore ReDoc Documentation](http://127.0.0.1:8000/redoc)

A structured API reference describing available endpoints, parameters, data models and responses.

### 6. Backend Health Check
🔗 [Check API Health Status](http://127.0.0.1:8000/api/health)

Check whether the backend service is running and responding successfully.

### 7. WebSocket – Live Match Updates

```text
ws://127.0.0.1:8000/ws?matchId=demo2&since=0
```

Provides real-time communication between the backend and frontend, delivering live ball-by-ball match updates without refreshing the page.

> **Important:** The frontend, backend, Swagger, ReDoc and health-check links above use localhost addresses. They are accessible only when the application is running on the same computer. Other visitors must clone and run the project locally, or use the public deployment links once available.

---

## ✨ Key Features

- **Live Match Dashboard:** View current scores, wickets, overs and run rate.
- **Real-Time Commentary:** Follow ball-by-ball match updates.
- **WebSocket Integration:** Receive automatic updates without refreshing.
- **User Authentication:** Register and log in securely.
- **Admin Match Management:** Control match status with administrator access.
- **Cricket Predictions:** Predict over-scoring outcomes.
- **Prediction Scoring:** Earn points based on prediction accuracy.
- **Dynamic Leaderboard:** Track user performance and rankings.
- **Multiple Users:** Support multiple fan accounts and shared live match updates.

## 🛠️ Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | React.js, JavaScript, HTML5, CSS3, Vite |
| Backend | Python, FastAPI, Uvicorn |
| Database | SQLite, PostgreSQL |
| ORM | SQLAlchemy |
| Real-Time Communication | WebSockets |
| Authentication | JWT, PyJWT, Argon2 |
| Version Control | Git, GitHub |

## ⚙️ Run the Project Locally

### Prerequisites
- Python 3.12+
- Node.js and npm
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/bommepallipadmalatha/Krikbuzz-Realtime-Cricket-Hub.git
cd Krikbuzz-Realtime-Cricket-Hub
```

### 2. Install Backend Dependencies

```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 3. Start the Backend

```powershell
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

### 4. Start the Frontend

Open a second terminal:

```powershell
cd frontend
npm install
npm run dev
```

### 5. Open the Application

- Frontend: http://localhost:5173/
- Backend: http://127.0.0.1:8000/
- Swagger: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

Both frontend and backend servers must be running.

## 🧪 Testing

Development validation includes:

- Backend Python compilation.
- Frontend production build.
- API health checks.
- User authentication.
- Admin match controls.
- Live match simulation.
- WebSocket communication.
- Prediction submission and scoring.
- Leaderboard updates.
- Multiple user interactions.

## 🔐 Security

- Argon2 password hashing.
- JWT-based authentication.
- Role-based admin authorization.
- Environment-based production configuration.
- Sensitive files excluded from Git.

Never commit passwords, JWT secrets or database credentials.

## ☁️ Deployment Status

Public deployment is planned. The production version will use cloud hosting for the frontend, backend and PostgreSQL database.

Public website and API documentation links will be added after deployment and verification.

## 👩‍💻 Developer

**Bommepalli Sri Harika Padma Latha**

- [GitHub Profile](https://github.com/bommepallipadmalatha)
- [LinkedIn Profile](https://linkedin.com/in/bommepalli-sri-harika-padmalatha)

---

⭐ If you like this project, consider giving the repository a star!

**Krikbuzz – Bringing Cricket Closer to Every Fan.**
