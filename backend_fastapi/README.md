# FastAPI Backend Setup & Documentation

## Overview
This directory contains the Python **FastAPI** backend for the **AI Recipe App**, fully migrated from Strapi v5 while preserving the existing **Neon PostgreSQL** database structure and application functionality.

## Project Structure
```text
backend_fastapi/
├── app/
│   ├── main.py              # FastAPI main app instance & middleware
│   ├── core/
│   │   ├── config.py        # Settings via Pydantic BaseSettings
│   │   ├── database.py      # Async SQLAlchemy engine & session maker
│   │   └── security.py      # Bearer token validation
│   ├── models/
│   │   └── all_models.py    # SQLAlchemy models (up_users, pantry_items, recipes, saved_recipes)
│   ├── schemas/
│   │   └── all_schemas.py   # Pydantic v2 schemas
│   ├── api/
│   │   └── routes/
│   │       ├── users.py     # User sync & roles endpoints
│   │       ├── pantry.py    # Pantry items CRUD endpoints
│   │       ├── recipes.py   # Recipes & saved recipes endpoints
│   │       └── health.py    # Health check endpoint
│   └── services/            # Async database business logic layer
├── tests/                   # Test suite
├── Dockerfile               # Production Docker container setup
├── docker-compose.yml       # Local Docker Compose setup
├── .env.example             # Example environment variables
└── requirements.txt         # Python dependencies
```

## Running Locally

1. Create Python virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create the database schema if your PostgreSQL database is new or missing the Strapi tables:
   ```bash
   python migrate.py create
   ```
4. Run Uvicorn development server:
   ```bash
   uvicorn app.main:app --reload --port 8000
   ```
5. Access Interactive API Docs:
   - Swagger UI: `http://localhost:8000/docs`
   - ReDoc: `http://localhost:8000/redoc`
   - Health Check: `http://localhost:8000/health`

## Database Migration

This project uses SQLAlchemy models to define the schema. If your database is empty or missing tables, run:

```bash
python migrate.py create
```

To drop all tables (use with caution):

```bash
python migrate.py drop
```

To recreate the schema from scratch:

```bash
python migrate.py recreate
```
