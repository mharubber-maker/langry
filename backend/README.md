# Langry ERP Backend

Production-oriented backend scaffold for a lingerie factory ERP.

This repository starts from the uploaded architecture notes and turns them into a practical implementation baseline with:

- Modular monolith boundaries
- Clean architecture layers
- Domain-first workflows
- Inventory and accounting safety rails
- CI pipeline and delivery checklist

## Why this structure

The uploaded design documents are strong on domain coverage, but they still carry operational risks if implementation starts directly from API endpoints or tables. This scaffold fixes that by enforcing:

- Shared status vocabulary for every document lifecycle
- Explicit workflow services before transaction endpoints
- Clear separation between domain logic and persistence
- Posting boundaries between operations and accounting
- Testable domain rules with standard-library unit tests

## Critical modules in phase 1

- `document_workflow`
- `branches`
- `inventory`
- `sales_orders`
- `purchase_requests`
- `accounting`

## Quick start

```bash
cd backend/deploy # navigate to the deployment directory
# عدل env/api.env حسب الحاجة
docker-compose up --build
```

## Quick start (Docker)

```bash
cd backend/deploy
# عدل env/api.env حسب الحاجة
docker-compose up --build
```

## Environment variables

- جميع متغيرات البيئة تقرأ من ملف واحد: `deploy/env/api.env`
- أهم المتغيرات: `APP_ENV`, `APP_PORT`, `DATABASE_URL`, `SECRET_KEY`, `LOG_LEVEL`

## Alembic migrations

- يتم تشغيل الهجرات تلقائياً عند بدء الحاوية (Docker)
- للتشغيل اليدوي:

```bash
alembic upgrade head
```

## Delivery order

1. Finalize shared enums, policies, and error contracts.
2. Build database models and Alembic migrations for critical path tables.
3. Implement repositories and application services for phase-1 modules.
4. Add integration tests for workflows.
5. Add background jobs and reporting read models.
6. Connect posting engine to accounting.

## Implemented in this baseline

- critical SQLAlchemy models for workflow, branches, inventory, sales, purchasing, and accounting
- Alembic phase-1 baseline migration
- repository implementations for numbering, status history, stock transfers, and journal entries
- reference seed preview in [backend_phase_one_seed.py](./backend_phase_one_seed.py)
- runtime create/list endpoints for core master data and posting profiles
- development-safe auth fallback with role-based permission expansion
- request tracing middleware and health endpoint
- repository-backed create/list/approve/post flows for purchase orders, purchase receipts, and sales invoices
- first-pass posting engine that resolves active profiles and creates balanced journal entries

## Runtime notes

- In `development`, requests without auth headers fall back to a bootstrap admin context.
- In stricter environments, send `X-User-Id` and `X-Roles` headers.
- Full test discovery runs with `python3 -m unittest discover app/tests`.
- Integration tests are skipped locally when `sqlalchemy` is not installed.

## Documentation

- [Critical Analysis](docs/architecture/critical-analysis.md)
- [Target Architecture](docs/architecture/target-architecture.md)
- [Execution Roadmap](docs/workflows/00-execution-roadmap.md)
- [Bootstrap To Production Pipeline](docs/workflows/bootstrap-to-production.md)
