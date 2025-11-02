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

