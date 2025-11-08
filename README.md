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

3. (Optional) Configure environment via .env

Create a `.env` file in the project root (copy from `.env.sample`) and set values. For real email delivery with Gmail, see the section below.

4. Run development server:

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

## Deployment

This site is currently deployed on Railway (application) and Vercel (apex redirect). If you prefer Render.com, you can deploy manually via their dashboard using similar build/start commands, but this repo no longer includes a `render.yaml` blueprint.

## Deploying on Railway (quick, no GitHub required)

This repo includes a `Procfile` and a start script that make Railway deployment easy.

What Railway will do
- Detect Python with Nixpacks
- Install `requirements.txt`
- Use `Procfile` to start the app (runs migrations, collects static files, launches Gunicorn)

Steps
1. Install Railway CLI (once):
	- macOS (Homebrew): `brew install railway` (or see https://railway.app/developers/cli)
2. Login and init in this folder:
	- `railway login`
	- `railway init`
3. First deploy:
	- `railway up`
4. In Railway dashboard → Variables, set:
	- `DJANGO_DEBUG=false`
	- `DJANGO_SECRET_KEY` (generate: `python -c "import secrets; print(secrets.token_urlsafe(50))"`)
	- `DJANGO_ALLOWED_HOSTS=<your-service>.up.railway.app` (add your custom domain later)
	- `DJANGO_CSRF_TRUSTED_ORIGINS=https://<your-service>.up.railway.app`
	- Email (optional):
	  - `EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend`
	  - `EMAIL_HOST=smtp.gmail.com`
	  - `EMAIL_PORT=587`
	  - `EMAIL_USE_TLS=true`
	  - `EMAIL_HOST_USER=you@gmail.com`
	  - `EMAIL_HOST_PASSWORD=<app-password>`
	  - `DEFAULT_FROM_EMAIL=Powernest Consulting <you@gmail.com>`
	  - `CONTACT_EMAIL_TO=troybenty@gmail.com`

Custom domain via Wix
1. In Railway → Settings → Domains, add `www.powernestconsulting.com` (or `app.powernestconsulting.com`).
2. Railway will show a DNS target (typically a CNAME to `*.up.railway.app`).
3. In Wix DNS, add a CNAME:
	- Host: `www` (or `app`)
	- Target: the value Railway provides (e.g., `your-svc.up.railway.app`)
4. In Django env on Railway, update:
	- `DJANGO_ALLOWED_HOSTS=www.powernestconsulting.com`
	- `DJANGO_CSRF_TRUSTED_ORIGINS=https://www.powernestconsulting.com`

That’s it — Railway will handle building and running; the script takes care of migrations and static files.

## Email via Gmail (App Password)

This project can read settings from a `.env` file using `python-dotenv`.

1. In Google Account → Security, enable 2-Step Verification.
2. In Security → App passwords, create a new App Password for "Mail" on "Other" (or choose "Mail" on your device). Copy the 16-character password (no spaces).
3. Copy `.env.sample` to `.env` and set:

```
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=true
EMAIL_HOST_USER=you@gmail.com
EMAIL_HOST_PASSWORD=your_16_char_app_password
DEFAULT_FROM_EMAIL=Powernest Consulting <you@gmail.com>
CONTACT_EMAIL_TO=troybenty@gmail.com
```

4. Restart the dev server. Submissions from the Contact page will send to `CONTACT_EMAIL_TO` with Reply-To set to the submitter's email.

Note: Some providers reject messages if the From address doesn’t match the authenticated user. Use your Gmail address in `DEFAULT_FROM_EMAIL`.

# Force deployment trigger
