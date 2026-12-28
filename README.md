# Knowledge Base API - Week 2

A Django and PostgreSQL project for managing knowledge base documents, categories, and tags. It builds on the Week 1 relational database design.

## Features

- Category, Tag, and Document models with author relationships
- Django Admin for creating, searching, and filtering documents
- A management command that generates 1,000 sample documents
- Fourteen ORM practice operations
- Two document list views for comparing query counts
- Django Debug Toolbar for inspecting SQL during local development

## Local setup

Use Python 3.12 or newer and a local PostgreSQL installation. From the project directory in PowerShell, create a virtual environment and install the dependencies.

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Create a PostgreSQL database named `knowledge_base_week2`. Copy `.env.example` to `.env` and enter your local database settings and a Django secret key. Keep `.env` private.

```powershell
Copy-Item .env.example .env
```

If you already have a local `.env`, keep it and update its values as needed.

Apply the committed migrations and inspect the migration status.

```powershell
python manage.py sqlmigrate documents 0001
python manage.py migrate
python manage.py showmigrations
```

Generate sample data and create a local admin account when needed.

```powershell
python manage.py seed_data
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/admin/` for the admin dashboard. The document list pages are available at `http://127.0.0.1:8000/documents/` and `http://127.0.0.1:8000/documents/optimized/`.

## ORM practice

The exercises are in `documents/orm_practice.py`. They cover filtering, ordering, counting, `Q`, `F`, aggregation, and annotation. Open `python manage.py shell` to import and call the functions.

## Query optimization

Rendering 10 documents took 31 queries in the original view and 2 in the optimized view during the `CaptureQueriesContext` comparison. The optimized view uses `select_related()` for authors and categories and `prefetch_related()` for tags.

See the [comparison report](docs/query-optimization.md) for details.

## Debug Toolbar screenshots

### Before optimization

![Unoptimized SQL query count](docs/screenshots/before.png)

### After optimization

![Optimized SQL query count](docs/screenshots/after.png)
