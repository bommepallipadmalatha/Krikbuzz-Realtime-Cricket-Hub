# 🏏 Krikbuzz – Real-Time Cricket Hub

### Real-Time Cricket Match Centre with Live Scores, Predictions and Leaderboard

Krikbuzz is a real-time cricket web application developed using React.js and FastAPI. It provides an interactive cricket experience with live match updates, ball-by-ball commentary, user authentication, match management, over predictions and a dynamic leaderboard.

The application uses WebSockets for real-time communication between the backend and frontend.

---

# 🌐 1. Project Links

## GitHub Repository

- [Krikbuzz GitHub Repository](https://github.com/bommepallipadmalatha/Krikbuzz-Realtime-Cricket-Hub)

## Local Application Links

> These links work when the corresponding local servers are running.

| Website / Resource | URL | Description |
|---|---|---|
| Krikbuzz Frontend | http://localhost:5173/ | Main cricket application |
| Backend API | http://127.0.0.1:8000/ | FastAPI backend |
| Swagger Documentation | http://127.0.0.1:8000/docs | Interactive API documentation |
| ReDoc Documentation | http://127.0.0.1:8000/redoc | Detailed API reference |
| Health Check | http://127.0.0.1:8000/api/health | Backend health status |

## WebSocket Connection

```text
ws://127.0.0.1:8000/ws?matchId=demo2&since=0
```

Description: Establishes a real-time connection for receiving cricket match updates and ball-by-ball information.

---

# 🏠 2. Application Pages and Features

## 2.1 Live Cricket Dashboard

**Purpose:** Main dashboard for following live cricket matches.

Features:
- Displays live match information.
- Shows current runs and wickets.
- Displays overs and run rate.
- Provides live match status.
- Receives automatic score updates.
- Shows the latest match commentary.

## 2.2 Live Match Centre

**Purpose:** Provides detailed information about an ongoing match.

Features:
- Live scoreboard.
- Current innings information.
- Runs, wickets and overs.
- Run rate.
- Ball-by-ball updates.
- Live commentary.
- Real-time WebSocket connection status.

## 2.3 Ball-by-Ball Commentary

**Purpose:** Displays each delivery as it happens.

Features:
- Runs scored on each delivery.
- Boundaries and sixes.
- Wickets.
- Over completion.
- Delivery descriptions.
- Automatic commentary updates.

## 2.4 User Registration

**Purpose:** Allows new users to create accounts.

Features:
- User registration.
- Account creation.
- Secure password hashing.
- Fan role assignment.

## 2.5 User Login

**Purpose:** Authenticates registered users.

Features:
- Email-based login.
- Password verification.
- JWT authentication.
- User session management.
- Protected application functionality.

## 2.6 Admin Dashboard and Match Management

**Purpose:** Allows administrators to control match operations.

Features:
- Admin authentication.
- Match status management.
- Start or resume a match.
- Pause a live match.
- Finish a match.
- Protected administrator operations.

## 2.7 Cricket Predictions

**Purpose:** Allows registered fans to predict the scoring outcome of an upcoming over.

Features:
- Prediction submission.
- Over-based prediction buckets.
- Prediction validation.
- Automatic prediction scoring.
- User prediction tracking.

## 2.8 Leaderboard

**Purpose:** Displays user performance based on prediction points.

Features:
- Total predictions.
- Exact predictions.
- Accumulated points.
- User ranking.
- Dynamic leaderboard updates.

## 2.9 Multiple User Support

**Purpose:** Allows multiple fans to access and interact with the application.

Features:
- Individual user accounts.
- Role-based authorization.
- Separate user predictions.
- Shared live match updates.
- Centralized leaderboard.

---

# ⚙️ 3. Backend Architecture

The backend is developed using Python and FastAPI.

### Backend Components

| Component | Responsibility |
|---|---|
| `api/auth.py` | Registration and login |
| `api/matches.py` | Match management |
| `api/balls.py` | Ball and score information |
| `api/predictions.py` | Prediction operations |
| `core/security.py` | JWT and password security |
| `core/dependencies.py` | Authentication and authorization |
| `database/connection.py` | Database connection |
| `database/init_db.py` | Database table initialization |
| `services/simulator.py` | Cricket delivery simulation |
| `websockets/manager.py` | WebSocket connection management |
| `websockets/routes.py` | WebSocket communication |
| `main.py` | FastAPI application entry point |

### Backend Functionality

- REST API development.
- Database operations.
- User authentication.
- Role-based access control.
- Live match simulation.
- Prediction processing.
- Leaderboard calculations.
- WebSocket broadcasting.

---

# 🔌 4. API Documentation

The backend exposes REST API endpoints through FastAPI.

### API Documentation Websites

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

### Main API Modules

| API Module | Description |
|---|---|
| Authentication | User signup and login |
| Matches | Retrieve and manage matches |
| Balls | Retrieve ball and scoring information |
| Predictions | Submit and retrieve predictions |
| Health | Check backend availability |

The exact endpoint methods and parameters can be explored through Swagger documentation.

---

# 🔄 5. Real-Time Communication

Krikbuzz uses WebSocket communication to deliver match updates without requiring users to refresh the page.

### Workflow

1. The backend cricket simulator generates a delivery.
2. The delivery is stored in the database.
3. The match score is updated.
4. Prediction scoring is processed.
5. The WebSocket manager broadcasts the update.
6. Connected frontend clients receive the update.
7. The dashboard refreshes the displayed match information.

This architecture supports multiple connected users viewing the same live match.

---

# 🧠 6. Prediction and Scoring System

The prediction system allows fans to predict the total runs scored in an over.

Prediction buckets:

- `0-5`
- `6-10`
- `11+`

Scoring system:

| Prediction Result | Points |
|---|---:|
| Exact prediction | 10 |
| Adjacent prediction | 5 |
| Incorrect prediction | 0 |

The leaderboard uses accumulated prediction points to display user performance.

---

# 🗄️ 7. Database Architecture

Krikbuzz uses SQLAlchemy for database operations.

### Database Models

| Model | Purpose |
|---|---|
| User | Stores user account information |
| Match | Stores match information and status |
| Ball | Stores ball-by-ball match records |
| Prediction | Stores fan predictions and scores |
| ChatMessage | Stores chat message records |

### Supported Databases

- SQLite for local development.
- PostgreSQL for production configuration.

---

# 🛠️ 8. Technology Stack

### Frontend
- React.js
- JavaScript
- HTML5
- CSS3
- Vite

### Backend
- Python 3.12
- FastAPI
- Uvicorn
- SQLAlchemy
- WebSockets

### Authentication and Security
- JWT
- PyJWT
- Argon2 password hashing
- Role-based access control

### Database
- SQLite
- PostgreSQL

### Development and Version Control
- Visual Studio Code
- Git
- GitHub
- PowerShell
- npm

---

# 📁 9. Project Structure

```text
Krikbuzz-Realtime-Cricket-Hub/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   ├── auth.py
│   │   │   ├── matches.py
│   │   │   ├── balls.py
│   │   │   └── predictions.py
│   │   │
│   │   ├── core/
│   │   │   ├── security.py
│   │   │   └── dependencies.py
│   │   │
│   │   ├── database/
│   │   │   ├── connection.py
│   │   │   └── init_db.py
│   │   │
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   │   └── simulator.py
│   │   │
│   │   ├── websockets/
│   │   │   ├── manager.py
│   │   │   └── routes.py
│   │   │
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

---

# 🚀 10. Installation and Local Setup

### Prerequisites

- Python 3.12+
- Node.js
- npm
- Git

### Step 1: Clone the Repository

```bash
git clone https://github.com/bommepallipadmalatha/Krikbuzz-Realtime-Cricket-Hub.git

cd Krikbuzz-Realtime-Cricket-Hub
```

### Step 2: Install Backend Dependencies

```powershell
cd backend

python -m venv venv

.\venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

### Step 3: Start Backend

```powershell
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

Backend:

http://127.0.0.1:8000/

### Step 4: Start Frontend

Open a separate PowerShell terminal:

```powershell
cd frontend

npm install

npm run dev
```

Frontend:

http://localhost:5173/

---

# 🧪 11. Testing and Validation

The following functionality has been tested during development:

- Backend Python compilation.
- Frontend production build.
- Backend health endpoint.
- User registration and login.
- Admin authentication.
- Match pause and resume.
- Live cricket simulation.
- WebSocket score updates.
- Prediction submission.
- Prediction point calculation.
- Leaderboard updates.
- Multiple fan account interaction.

### Frontend Production Build

```powershell
cd frontend

npm.cmd run build
```

### Backend Compilation Check

```powershell
.\backend\venv\Scripts\python.exe -m compileall .\backend\app
```

---

# 🔐 12. Security

- Passwords are stored using secure hashing.
- JWT tokens are used for authentication.
- Admin endpoints use role-based authorization.
- Production secrets are configured through environment variables.
- Local database files and sensitive environment files are excluded from Git.

Never publish passwords, JWT secrets, database credentials or private environment files.

---

# ☁️ 13. Deployment

Public deployment is planned.

Intended production architecture:

| Component | Planned Hosting |
|---|---|
| React Frontend | Static web hosting |
| FastAPI Backend | Cloud application hosting |
| PostgreSQL | Managed cloud database |
| WebSocket | Secure WebSocket connection |
| API Documentation | Public Swagger and ReDoc URLs |

Public deployment links will be added after deployment and testing.

---

# 👩‍💻 14. Developer

**Bommepalli Sri Harika Padma Latha**

- GitHub: https://github.com/bommepallipadmalatha
- LinkedIn: https://linkedin.com/in/bommepalli-sri-harika-padmalatha

---

# 🎯 15. Project Objective

The objective of Krikbuzz is to develop an interactive real-time cricket platform that combines live match simulation, WebSocket communication, secure user authentication, prediction-based engagement and leaderboard functionality.

The project demonstrates practical implementation of full-stack development, REST APIs, database integration, real-time communication and application security.

---

⭐ If you find this project interesting, please consider starring the repository!

**Krikbuzz – Bringing Cricket Closer to Every Fan.**
