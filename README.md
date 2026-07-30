# Code Sentinel – AI-Powered SAST Code Scanner

Code Sentinel is an AI-powered Static Application Security Testing (SAST) tool. It scans GitHub repositories for security vulnerabilities using Groq LLaMA3 and the GitHub API.

---

## 🛠️ Project Setup & Installation

Follow these steps to set up the project locally:

### 1. Environment Configuration (`.env`)
The `.env` file is ignored to protect API keys and sensitive credentials.
Copy `.env.example` to a new file named `.env`:

```bash
cp .env.example .env
```

Fill in the required values in `.env`:
* **`GROQ_API_KEY`**: Your API key from the [Groq Console](https://console.groq.com/).
* **`GITHUB_TOKEN`**: Personal Access Token for GitHub API access.
* **`GITHUB_CLIENT_ID` & `GITHUB_CLIENT_SECRET`**: OAuth credentials from your GitHub OAuth app.
* **`SECRET_KEY`**: Random secure string for JWT generation.

---

### 2. Frontend Node Packages (`node_modules`)
Navigate to the `front` folder and install dependencies:

```bash
cd front
npm install
```

---

### 3. Backend Python Virtual Environment (`venv`)
Create and activate a Python virtual environment, then install dependencies:

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows PowerShell/CMD)
.\venv\Scripts\activate

# Activate (Mac/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

---

### 4. Database Setup & Migrations
Run Alembic database migrations to generate required database tables:

```bash
alembic upgrade head
```

---

## 🚀 Running the Stack

### Option A: Using Docker Compose (Recommended)

Docker Compose manages all required services in a single command:
- **Frontend**: Vite + React dev server (`port 5173`)
- **Backend**: FastAPI API server (`port 8000`)
- **Celery Worker**: Background scan processor
- **PostgreSQL**: Database (`port 5432`)
- **Redis**: Task broker (`port 6379`)

Run:
```bash
docker compose up --build
```
Or use the convenience scripts:
- **Windows (Backend + Vercel Tunnel)**: `.\start_backend_and_tunnel.bat`
- **Windows (Docker only)**: `.\run_docker.ps1`
- **Linux / macOS**: `./run_docker.sh`

Access points:
- **Frontend**: [http://localhost:5173](http://localhost:5173)
- **API Documentation**: [http://localhost:8000/docs](http://localhost:8000/docs)

---

### Option B: Local Development (Without Docker)

1. **Start Database & Redis**: Ensure PostgreSQL and Redis servers are running locally.
2. **Run Alembic Migrations**:
   ```bash
   alembic upgrade head
   ```
3. **Start FastAPI Backend**:
   ```bash
   uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
   ```
4. **Start Celery Worker**:
   ```bash
   # Windows:
   celery -A backend.celery_app worker --loglevel=info -P solo
   # Linux/macOS:
   celery -A backend.celery_app worker --loglevel=info
   ```
5. **Start Frontend**:
   ```bash
   cd front
   npm run dev
   ```

---

## 🌐 Hosting Frontend on Vercel with Local Backend

To host the frontend on **Vercel** while keeping the backend running locally:

1. **Expose Local Backend via HTTPS Tunnel**:
   ```bash
   # Option 1: ngrok
   ngrok http 8000
   
   # Option 2: localtunnel
   npx localtunnel --port 8000
   ```
2. **Deploy `front/` directory to Vercel**:
   - Set **Root Directory** to `front`.
   - Set Environment Variable: `VITE_API_URL` = `https://<your-tunnel-url>`.
3. **Configure Backend CORS (`.env`)**:
   - Set `FRONTEND_URL=https://your-project.vercel.app` in your local `.env`.