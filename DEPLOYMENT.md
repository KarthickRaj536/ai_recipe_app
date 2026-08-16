# Deployment & Production Guide

## Running FastAPI Backend

### Local / Direct Python
```bash
cd backend_fastapi
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### Docker / Docker Compose
```bash
cd backend_fastapi
docker-compose up --build -d
```

### Production Checklist
- [x] CORS configuration set via `CORS_ORIGINS`
- [x] Connection pooling using SQLAlchemy Async Engine
- [x] SSL enabled for Neon PostgreSQL (`ssl=require`)
- [x] Health check endpoint (`GET /health`)
- [x] OpenAPI Swagger documentation (`/docs`)
