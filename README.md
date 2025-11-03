# Powernest Consulting Website

A simple Django site with pages: Home, About, Services, Reviews, Colleges Visited, and Contact.

## Setup

1. Create and activate a virtual environment (already configured by this workspace at `.venv`).
2. Install dependencies:

```
pip install -r requirements.txt
```

Or if no requirements file is used:

```
pip install django==5.1.2
```

3. Run development server:

```
python manage.py migrate
python manage.py runserver
```

Visit http://127.0.0.1:8000/

## Structure
- `config/` – Django project settings and URLs
- `pages/` – App with views and URLs for the static pages
- `templates/` – HTML templates (with a shared `base.html`)
- `static/` – CSS and other static assets

## Deploying (Render recommended)

This repo is prepped for one-click-ish deploys on Render using `render.yaml`, Gunicorn, and WhiteNoise for static files.

Option A: From Render dashboard (GUI)
- Push this repo to GitHub.
- In Render, create a new Web Service → Connect your repo → Choose root as project directory.
- Environment: Python
- Build command:
	- `pip install -r requirements.txt`
	- `python manage.py collectstatic --noinput`
	- `python manage.py migrate --noinput`
- Start command:
	- `gunicorn config.wsgi:application --workers=2 --timeout=120 --log-file -`
- Set environment variables:
	- `PYTHON_VERSION=3.12`
	- `DJANGO_DEBUG=false`
	- `DJANGO_SECRET_KEY` (generate a random string)
	- `DJANGO_ALLOWED_HOSTS=<your-service>.onrender.com` (and/or your custom domain)
	- `DJANGO_CSRF_TRUSTED_ORIGINS=https://<your-service>.onrender.com`
- Render will assign you a URL like `https://<your-service>.onrender.com`.

Option B: Use render.yaml
- In Render, click New → Blueprint → point to this repo.
- Render reads `render.yaml` and sets everything up automatically. You can customize names/plan.

Static files
- WhiteNoise is enabled via middleware and STORAGES settings; `collectstatic` publishes to `staticfiles/`.
- No separate CDN is required for a small site; you can add one later if desired.

Database
- This site currently uses SQLite and defines no models, so a managed database isn’t required.
- If you add models later, consider switching to Postgres in production and adding `psycopg2-binary` to `requirements.txt`.

Custom domain and HTTPS
- Add your domain in Render → Custom Domains → follow DNS instructions; HTTPS certs are automatic.

Other platforms (alternatives)
- Railway: use the included `Procfile`; add the same env vars and build steps.
- Fly.io/Docker: add a `Dockerfile` and `fly.toml` (not included here) and deploy with `flyctl`.

