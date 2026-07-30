@echo off
title CodeSentinel - Backend & Permanent Tunnel Launcher
cls
echo ===================================================
echo   🚀 CodeSentinel - Starting Docker Backend & Tunnel
echo ===================================================
echo.

echo [1/2] Starting Docker Backend containers (Postgres, Redis, FastAPI, Celery)...
docker compose up -d
if %errorlevel% neq 0 (
    echo.
    echo ❌ Failed to start Docker containers. Make sure Docker Desktop is running!
    pause
    exit /b %errorlevel%
)

echo 🟢 Docker containers are UP and RUNNING on http://localhost:8000
echo.

echo [2/2] Launching Permanent Tunnel (https://expomini-backend-app.loca.lt)...
echo.
echo ===================================================
echo  🟢 PERMANENT BACKEND URL FOR VERCEL:
echo     https://expomini-backend-app.loca.lt
echo ===================================================
echo.
echo NOTE: Keep this window open while testing your Vercel app.
echo.

cmd /c npx localtunnel --port 8000 --subdomain expomini-backend-app

pause
