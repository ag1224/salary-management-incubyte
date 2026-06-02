# Salary Management System — Architecture

## System Diagram

```mermaid
flowchart LR
  subgraph frontend [React_Vite]
    UI[Pages_and_Components]
  end
  subgraph backend [FastAPI]
    API[REST_Routes]
    SVC[Service_Layer]
    REPO[Repository_Layer]
  end
  DB[(PostgreSQL)]
  UI -->|HTTP_JSON| API
  API --> SVC
  SVC --> REPO
  REPO --> DB
```

## Layers

### Frontend (React 18 + Vite + TypeScript)

- **Pages**: Dashboard, Employees list, Employee detail
- **State**: TanStack Query for server state, caching, pagination
- **UI**: shadcn/ui components, recharts for analytics charts
- **API client**: Typed fetch wrapper to `/api/*`

### Backend (FastAPI)

| Layer | Responsibility |
|-------|----------------|
| **Routes** | HTTP validation, status codes, CORS |
| **Services** | Business rules (duplicate email, salary validation), orchestration |
| **Repositories** | SQLAlchemy queries (CRUD, filters, analytics aggregations) |
| **Models** | SQLAlchemy 2.0 ORM entities |
| **Schemas** | Pydantic v2 request/response DTOs |

### Database (PostgreSQL 16)

- Alembic migrations for schema evolution
- Indexes: `country`, `department`, `full_name` (for ILIKE search)
- Median salary via `percentile_cont(0.5)`

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/health` | Health check |
| GET | `/api/employees` | Paginated list with filters |
| POST | `/api/employees` | Create employee |
| GET | `/api/employees/{id}` | Get by ID |
| PUT | `/api/employees/{id}` | Update employee |
| DELETE | `/api/employees/{id}` | Delete employee |
| GET | `/api/analytics/summary` | Global stats |
| GET | `/api/analytics/by-country` | Avg salary & headcount by country |
| GET | `/api/analytics/by-department` | Avg salary by department |

## Test Strategy

- **Unit tests**: Service + repository against test DB (transaction rollback)
- **Integration tests**: httpx AsyncClient against FastAPI app
- **Frontend**: Vitest for utility functions (currency formatting, query params)

## Deployment

Docker Compose: `postgres` → `api` (Alembic migrate + uvicorn) → `frontend` (nginx proxy `/api` to backend).
