# Code Sentinel – AI-Powered SAST Code Scanner

Code Sentinel is an AI-powered Static Application Security Testing (SAST) tool. It scans GitHub repositories for security vulnerabilities using Groq LLaMA3 and the GitHub API.

---

## Running in Docker (Recommended)

Docker Compose manages all five services required for Code Sentinel:
1. **Frontend**: Vite + React dev server (port `5173`)
2. **Backend**: FastAPI API server (port `8000`)
3. **Celery Worker**: Background task worker for scanning repositories
4. **PostgreSQL**: Database for user and scan data (port `5432`)
5. **Redis**: Broker/result backend for Celery (port `6379`)

### Quick Start

To launch the entire application suite in Docker:

#### On Windows (PowerShell):
Run the provided PowerShell script from the project root:
```powershell
.\run_docker.ps1
```

#### On WSL / Linux / macOS (Bash):
Run the provided shell script from the project root:
```bash
./run_docker.sh
```

Once all services are up:
- **Frontend Dashboard**: [http://localhost:5173](http://localhost:5173)
- **Backend API Swagger docs**: [http://localhost:8000/docs](http://localhost:8000/docs)

### Configuring GitHub OAuth Credentials

The default `GITHUB_CLIENT_ID` in the `.env` file is registered with a callback URL pointing to a remote server. To run the GitHub login flow locally, you **must configure your own GitHub OAuth application**:

1. Go to your **GitHub Settings** -> **Developer settings** -> **OAuth Apps** -> **Register a new application** ([Direct Link](https://github.com/settings/developers)).
2. Fill in the details:
   - **Application name**: `Code Sentinel (Local)`
   - **Homepage URL**: `http://localhost:5173`
   - **Authorization callback URL**: `http://localhost:8000/auth/github/callback`
3. Click **Register application**.
4. Generate a **Client Secret**.
5. Copy the **Client ID** and **Client Secret**, and update them in your `.env` file:
   ```env
   GITHUB_CLIENT_ID=your_new_client_id
   GITHUB_CLIENT_SECRET=your_new_client_secret
   ```
6. Rebuild and restart the Docker containers to apply the changes:
   ```bash
   docker compose down
   # Run the start script again
   ```

### Stopping Services
To stop and remove all running containers:
```bash
docker compose down
```

### Troubleshooting: Docker Daemon API Version Mismatch
If you get an error like `500 Internal Server Error ... check if the server supports the requested API version`, your Docker CLI is requesting an API version that is newer than your Docker Desktop engine. 

The startup scripts automatically set `DOCKER_API_VERSION=1.44` to address this issue. If running manually, prepend it to your command:
- **PowerShell**: `$env:DOCKER_API_VERSION="1.44"; docker compose up --build`
- **Bash**: `DOCKER_API_VERSION=1.44 docker compose up --build`

---

## Local Development (Without Docker)

If you prefer to run services individually without Docker, ensure you have PostgreSQL and Redis installed and running locally.

### 1. Prerequisites
- **Redis**: Start the Redis server:
  ```bash
  sudo service redis-server start
  ```
- **PostgreSQL**: Ensure your database is running and credentials match your `.env` file.

### 2. Backend FastAPI Server
Set up your virtual environment, install dependencies, and run:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: .\venv\Scripts\activate
pip install -r requirements.txt
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

### 3. Celery Background Worker
Run the Celery worker to process scanning tasks:
```bash
# On Windows, -P solo is required for stability:
celery -A backend.celery_app worker --loglevel=info -P solo

# On Linux/macOS:
celery -A backend.celery_app worker --loglevel=info
```

### 4. Frontend Dev Server
Navigate to the frontend folder, install dependencies, and start:
```bash
cd front
npm install
npm run dev
```
Access the dashboard at [http://localhost:5173](http://localhost:5173).