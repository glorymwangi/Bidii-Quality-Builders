# Bidii Quality Builders — Django App

A Django application to manage customers, estimates, jobs, material orders and invoices for Bidii Quality Builders. Includes a simple dashboard that uses Matplotlib for visualisations.

## Requirements

- Python 3.10+
- pip

## Setup (local)

1. Create and activate a virtual environment:

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
```

2. Install requirements:

```bash
pip install -r requirements.txt
```

3. Copy `.env.example` to `.env` and adjust settings (SECRET_KEY, DEBUG, DB settings if needed). Default uses SQLite.

4. Run migrations and load sample data:

```bash
python manage.py migrate
python manage.py loaddata fixtures/sample_data.json
```

5. Create a superuser:

```bash
python manage.py createsuperuser
```

6. Run the server:

```bash
python manage.py runserver
```

Visit http://127.0.0.1:8000/ to view the app and http://127.0.0.1:8000/admin/ for admin.

## Tests

Run unit tests:

```bash
python manage.py test
```
