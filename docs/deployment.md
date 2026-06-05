# Deployment

The current deployment baseline is Docker Compose. The structure is prepared so
the same services can later be mapped to Coolify resources.

## Local Development

```bash
make setup
make dev
```

`make setup` creates `.env` from `.env.example` if needed and builds the
development images. It does not delete Docker volumes.

## Service Images

- API image: `apps/api/Dockerfile`
- Web image: `apps/web/Dockerfile`
- Worker image: `apps/worker/Dockerfile`

Compose baselines:

- Development: `infra/docker-compose.dev.yml`
- Staging: `infra/docker-compose.staging.yml`
- Production: `infra/docker-compose.prod.yml`

## Environment Variables

Start from `.env.example` and replace placeholder values before using a real
environment. Do not commit a populated `.env` file.

Important variables:

- `DATABASE_URL`
- `REDIS_URL`
- `POSTGRES_DB`
- `POSTGRES_USER`
- `POSTGRES_PASSWORD`
- `NEXT_PUBLIC_API_URL`
- `INTERNAL_API_URL`

## Coolify Notes

For Coolify, create separate services for web, api, worker, postgres, and redis.
Use internal service URLs for container-to-container traffic and public URLs only
for browser-facing values such as `NEXT_PUBLIC_API_URL`.

Keep persistent storage on PostgreSQL and Redis volumes only. Do not remove
volumes during deployment troubleshooting unless a deliberate data reset is
approved.

## Backups

Use `docs/backup.md` before risky deployments, migrations, or manual production
operations.
