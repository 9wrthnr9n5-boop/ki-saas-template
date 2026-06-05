# KI SaaS Template

Reusable starter template for KI-supported SaaS projects such as GMP-KI,
RideIQ, and future products.

## Stack

- Frontend: Next.js with TypeScript
- Backend: FastAPI with Python
- Worker: Python base service
- Database: PostgreSQL
- Cache/Queue: Redis
- Local deployment: Docker Compose
- Remote development: Dev Container
- CI: GitHub Actions

## Quick Start

```bash
make setup
make dev
```

Then open:

- Web: http://localhost:3000
- API health: http://localhost:8000/health

## Common Commands

```bash
make dev
make stop
make logs
make test
make lint
make build
```

## Repository Layout

```text
apps/api      FastAPI backend
apps/web      Next.js frontend
apps/worker   Python worker base
docs          Architecture, deployment, and security notes
infra         Docker Compose files
packages      Shared project packages and future extensions
```
