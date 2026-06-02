# Salary Management System

Full-stack employee salary management for ACME Corp HR managers. Built with **FastAPI**, **PostgreSQL**, and **React/Vite**, developed using strict TDD.

## Quick Start (Docker)

```bash
docker compose up --build
```

- Frontend: http://localhost
- API: http://localhost:8000
- API docs: http://localhost:8000/docs

### Seed 10,000 employees

```bash
docker compose exec api python -m scripts.seed
```

## Local Development

### Prerequisites

- Python 3.11+
- Node.js 20+
- PostgreSQL 16

### Database setup

```bash
createdb salary_management
createdb salary_management_test
```

### Backend

```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
alembic upgrade head
export TEST_DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/salary_management_test
pytest -v
uvicorn app.main:app --reload
```

### Seed (local)

```bash
cd backend
python -m scripts.seed
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173 (proxies `/api` to backend).

### Frontend tests

```bash
cd frontend && npm test
```

## Project Structure

```
docs/           Requirements, architecture, AI usage log
backend/        FastAPI app, tests, Alembic, seed script
frontend/       React dashboard, employee list, detail pages
docker-compose.yml
```

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/health` | Health check |
| GET/POST | `/api/employees` | List / create |
| GET/PUT/DELETE | `/api/employees/{id}` | CRUD |
| GET | `/api/analytics/summary` | Global pay stats |
| GET | `/api/analytics/by-country` | Country breakdown |
| GET | `/api/analytics/by-department` | Department breakdown |

## TDD Workflow

Each feature follows red → green → refactor:

1. Write failing pytest test
2. Implement minimal code to pass
3. Refactor when green

See `docs/AI_USAGE.md` for implementation notes.

## Demo

Record a short screen capture showing:

1. Dashboard analytics charts
2. Employee search and filters
3. Inline salary edit
4. Employee detail edit
