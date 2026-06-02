# AI Usage Log

## Tooling

This project was implemented with Cursor Agent (Claude) following a pre-written TDD implementation plan.

## Prompts & Workflow

1. **Plan-first**: A detailed TDD plan defined test order (Phases 0–5), tech stack, and commit cadence before any code.
2. **Strict TDD**: Each feature started with a failing pytest test, then minimal production code to pass.
3. **Layer order**: Repository → Service → API routes → Frontend pages.
4. **Docs first**: Requirements, architecture, and this AI usage doc committed before application code.

## Trade-offs

| Decision | Rationale |
|----------|-----------|
| No auth in v1 | Faster delivery; documented in requirements |
| Transaction rollback in tests | Speed and isolation vs. full DB reset per test |
| Currency per employee, no FX | Avoids incorrect cross-currency totals in analytics |
| Service layer tested before HTTP | Keeps business logic tests fast and focused |
| Seed test uses smaller count | Full 10k in script; test verifies idempotency with 100 rows |

## Human Review Points

- Verify Docker Compose on target machine (PostgreSQL port conflicts)
- Manual UI demo for inline salary edit and chart rendering
- Confirm median calculation matches PostgreSQL `percentile_cont` expectations
