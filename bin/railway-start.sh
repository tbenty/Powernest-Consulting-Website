#!/usr/bin/env bash
set -euo pipefail

# Ensure the database is up to date
python manage.py migrate --noinput

# Collect static assets for WhiteNoise
python manage.py collectstatic --noinput

# Start Gunicorn with optimized settings for Railway Hobby
exec gunicorn config.wsgi:application \
  --bind 0.0.0.0:${PORT:-8000} \
  --workers ${WEB_CONCURRENCY:-2} \
  --threads ${WEB_THREADS:-4} \
  --worker-class gthread \
  --worker-tmp-dir /dev/shm \
  --timeout 120 \
  --keepalive 5 \
  --max-requests 1000 \
  --max-requests-jitter 50 \
  --log-file -
