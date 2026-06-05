# Architecture

This repository is a reusable template for KI-supported SaaS products. It keeps
the product-specific code in `apps/*` and shared or reusable assets in
`packages/*`.

## Services

- `apps/web`: Next.js frontend with TypeScript. It is the user-facing app and
  reads public browser configuration from `NEXT_PUBLIC_*` variables.
- `apps/api`: FastAPI backend. It exposes `GET /health` and is the place for
  product APIs, authentication integration, and database access.
- `apps/worker`: Python worker base. It is intended for background jobs,
  queue consumers, scheduled tasks, and KI pipeline work.
- `postgres`: PostgreSQL database for application state.
- `redis`: Redis for cache, lightweight queues, and coordination primitives.

## Local Runtime

`infra/docker-compose.dev.yml` starts all services for development. The app
containers mount their corresponding `apps/*` directories so source changes are
picked up without rebuilding the full stack.

Default endpoints:

- Web: `http://localhost:3000`
- API: `http://localhost:8000`
- API health: `http://localhost:8000/health`
- Web health: `http://localhost:3000/api/health`

## Extension Points

- Add product-specific API routers under `apps/api/app`.
- Add frontend routes and reusable UI under `apps/web/app`.
- Add queue and task modules under `apps/worker/app`.
- Add shared prompts, KI tools, schemas, or generated clients under `packages`.
