# AuthPortal — Django + Docker Auth Starter

A clean, production-ready Django authentication project with login, registration, and a dashboard. Includes PostgreSQL, Nginx, and Docker Compose.

---

## 🗂 Project Structure

```
django_auth/
├── core/                  # Django project settings & urls
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── accounts/              # Auth app (models, views, forms)
│   ├── models.py          # UserProfile model
│   ├── views.py           # login, register, dashboard, logout
│   ├── forms.py           # LoginForm, RegisterForm
│   ├── urls.py
│   ├── signals.py         # Auto-create UserProfile on User save
│   └── apps.py
├── templates/
│   ├── base.html
│   ├── registration/
│   │   ├── login.html
│   │   └── register.html
│   └── dashboard/
│       └── dashboard.html
├── static/
│   ├── css/main.css
│   └── js/main.js
├── Dockerfile
├── docker-compose.yml
├── nginx.conf
├── requirements.txt
└── .env.example
```

---

## 🚀 Quick Start

### 1. Clone / copy the project
```bash
cd django_auth
```

### 2. Set up environment
```bash
cp .env.example .env
# Edit .env with your values (especially SECRET_KEY in production)
```

### 3. Build & run with Docker Compose
```bash
docker compose up --build
```

That's it! The startup command automatically runs migrations.

### 4. Create a superuser (optional)
```bash
docker compose exec web python manage.py createsuperuser
```

---

## 🌐 Access

| URL | Description |
|-----|-------------|
| http://localhost | App via Nginx (port 80) |
| http://localhost:8000 | App direct via Gunicorn |
| http://localhost/login/ | Login page |
| http://localhost/register/ | Registration page |
| http://localhost/dashboard/ | Dashboard (requires login) |
| http://localhost/admin/ | Django admin |

---

## 🔧 Development (without Docker)

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up SQLite for local dev (edit settings.py DB section)
python manage.py migrate
python manage.py runserver
```

---

## 📦 Tech Stack

- **Django 5** — Web framework
- **PostgreSQL 16** — Database
- **Gunicorn** — WSGI server
- **Nginx** — Reverse proxy + static files
- **Docker + Compose** — Containerization

---

## 🔒 Features

- User registration with first/last name, email, username
- Login with session management
- Auto-created `UserProfile` via Django signals
- Protected dashboard with `@login_required`
- Flash messages (success, error, info)
- Django admin integration
- Ready for production with Nginx + Gunicorn

---

## 🏭 Production Checklist

- [ ] Set `DEBUG=False` in `.env`
- [ ] Set a strong random `SECRET_KEY`
- [ ] Add your domain to `ALLOWED_HOSTS`
- [ ] Use a strong `DB_PASSWORD`
- [ ] Configure HTTPS (SSL) in Nginx
- [ ] Set up proper logging
