#!/bin/bash

# Exit immediately if a command exits with a non-zero status
set -e

echo "==> Running Alembic Database Migrations..."
# Try to run migrations if alembic config exists
if [ -f "alembic.ini" ]; then
    alembic upgrade head || echo "Migration warning: could not run migrations automatically."
fi

echo "==> Starting Celery worker in the background..."
celery -A backend.celery_app worker --loglevel=info -P solo &

echo "==> Starting FastAPI application..."
exec uvicorn backend.main:app --host 0.0.0.0 --port 8000
