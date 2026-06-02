# Salary Management System — Requirements

## Overview

ACME Corp needs a salary management application for HR managers to view, search, filter, and update employee compensation across a global workforce (~10,000 employees).

## In Scope

| Feature | Description |
|---------|-------------|
| Employee CRUD | Create, read, update, delete employees with: full name, email, country, department, job title, salary, currency |
| Paginated list | Default page size 50; search by name (partial match); filter by country, department, salary range |
| Analytics dashboard | Total payroll, headcount, global salary stats (min/max/median/avg), breakdowns by country and department |
| Seed data | Script to populate 10,000 employees across ~5 countries (US, UK, IN, DE, AU) |
| React UI | Dashboard, employee list with filters, employee detail/edit |

## Out of Scope (v1)

| Feature | Reason |
|---------|--------|
| Auth / RBAC | Single HR persona assumed; JWT can be added later |
| Payroll runs, payslips, tax | Compensation visibility only, not payroll processing |
| Salary history / audit trail | Deferred to v2 |
| Excel import/export | Not required for assessment |
| Multi-tenant / org hierarchy | Single org model |
| Currency conversion | Each employee stores native currency; analytics grouped by country |

## Data Model

- **Employee**: `id`, `full_name`, `email` (unique), `country`, `department`, `job_title`, `salary` (non-negative decimal), `currency`, `created_at`, `updated_at`

## Non-Functional

- API response time suitable for 10k records (indexes on country, department, full_name)
- Deterministic, fast pytest suite with transaction rollback per test
- Docker Compose for one-command local deploy

## Acceptance Criteria

1. HR manager can list, search, and filter employees
2. HR manager can view and edit individual employee records
3. Dashboard shows org-wide pay insights
4. `pytest` passes; `docker compose up --build` runs the stack
