# Job Trail Simulator

An interactive full-stack career simulation platform that lets students and aspiring developers practice real-world tech tasks—debugging, code analysis, SQL injection sanitization, feature building, REST API implementation, database design, and system architecture—with AI-powered feedback.

## Live Demo

- **Frontend (Vercel):** https://job-trail-simulator-pi.vercel.app
- **Backend API (Render):** https://job-trail-simulator-backend.onrender.com
- **API Health Check:** https://job-trail-simulator-backend.onrender.com/health

> *Note: The backend runs on Render's free tier, so the first request after 15 minutes of inactivity may take ~30–50 seconds to wake up.*

## Screenshots

| System Design Canvas | Adding Architecture Components |
| :---: | :---: |
| ![System Design Initial Canvas](frontend/src/components/simulation/initial_canvas_state.png) | ![Load Balancer Added](frontend/src/components/simulation/load_balancer_added.png) |

| API Gateway Drag & Connect | Feedback Report Modal |
| :---: | :---: |
| ![API Gateway Dragged](frontend/src/components/simulation/api_gateway_dragged.png) | ![Task Feedback Modal](frontend/src/components/simulation/submit_feedback_modal.png) |

## Features

- **Authentication & Accounts:** Email/password signup and login (JWT + PBKDF2-SHA256 hashing), Google OAuth Sign-In, and password reset via SendGrid email.
- **Role & Level Tracks:** Explore 5 IT career roles (**Software Developer** active; **UI/UX Designer**, **Data Analyst**, **Software Tester**, **Database Developer** listed as upcoming) across **Beginner**, **Intermediate**, and **Professional** levels.
- **Interactive Simulations:**
  - Bug fixing & code editor (`DevSimulation`)
  - Code explanation & static analysis (`CodeExplanationPage`)
  - SQL injection debugging (`SanitizeSimulation`)
  - Multi-file To-Do priority feature (`ToDoFeatureSimulation`)
  - REST API endpoint builder & tester (`RestApiSimulation`)
  - Database console & schema task (`DBSimulation`)
  - Drag-and-drop system design canvas (`SystemDesignSimulation`)
- **AI Evaluation & Course Recommendations:** Submissions are evaluated server-side using Google Gemini (`gemini-flash-latest`), returning scores, strengths/improvements, and learning recommendations.
- **Dashboard, Profile & Notifications:** Track simulations started, hours learned, earned badges (with LinkedIn share link), submission history chart, wishlist, editable profile, and persistent read/unread/delete notifications.
- **Light & Dark Mode:** Built-in theme toggle persisted in local storage.

## Tech Stack

- **Frontend:** React 19, Vite 7, React Router 7, Tailwind CSS 3, Axios, Lucide React, Recharts
- **Backend:** FastAPI, SQLAlchemy, SQLite, Pydantic, Uvicorn, Python-Jose (JWT), Passlib
- **Integrations:** Google Gemini API (`google-generativeai`), Google Identity Services (`google-auth`), SendGrid Email API
- **Deployment:** Vercel (Frontend) + Render (Backend) + Docker Compose (optional local container setup)

## Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/kavyamohanan476/Job-trail-simulator.git
cd Job-trail-simulator
```

### 2. Backend Setup

```bash
cd backend
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
cp .env.example .env
```

Update `backend/.env` with your credentials:

- `DATABASE_URL` (default: `sqlite:///./jts.db`)
- `SECRET_KEY` (strong random string for JWT signing)
- `GEMINI_API_KEY` (from Google AI Studio)
- `SENDGRID_API_KEY` and `FROM_EMAIL` (for password reset emails)
- `GOOGLE_CLIENT_ID` (for Google Sign-In)
- `FRONTEND_URL` and `ALLOWED_ORIGINS` (default: `http://localhost:5173`)

Start the backend (database tables and catalog jobs/tasks are seeded automatically on startup):

```bash
uvicorn main:app --reload --port 8001
```

### 3. Frontend Setup

```bash
cd ../frontend
npm install
cp .env.example .env
```

Set `frontend/.env`:

- `VITE_API_URL=http://localhost:8001`
- `VITE_GOOGLE_CLIENT_ID=<same Google OAuth Client ID as backend>`

Start the dev server:

```bash
npm run dev
```

Visit `http://localhost:5173`.

### Optional: Docker Compose

```bash
docker-compose up --build
```

## Known Limitations

- **Client-side automated test execution:** The backend does not yet run user-submitted JavaScript/Python code inside a sandboxed server-side runner. Client-supplied `/* STATUS:PASSED */` / `/* STATUS:FAILED */` markers are stripped and ignored server-side so scores cannot be spoofed, and grading relies on Google Gemini AI evaluation.
- **LinkedIn Sign-In:** Removed until real LinkedIn OAuth 2.0 integration is added.
- **Free-tier persistence:** On Render's free plan, SQLite storage resets on restarts/redeploys. Catalog jobs and tasks are automatically re-seeded on startup, while user accounts and submissions require a persistent database (e.g., Postgres) for permanent storage.
- **Upcoming roles:** UI/UX Designer, Data Analyst, Software Tester, and Database Developer are currently preview/upcoming tracks.

## Role

**Kavya Mohan** — Solo Full-Stack Developer (academic project): designed and built the React frontend, FastAPI backend, SQLite schema/seeding, interactive simulation UIs, Gemini AI evaluation flow, Google OAuth & SendGrid integration, and Vercel/Render deployment.
