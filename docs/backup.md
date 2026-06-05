# Backup

The template keeps persistent runtime data in PostgreSQL and Redis volumes. Back
up both before risky deployments, schema migrations, dependency upgrades, or
manual troubleshooting.

## PostgreSQL

Create a local backup directory first:

```bash
mkdir -p backups
```

Dump the database from the production Compose stack:

```bash
docker compose -f infra/docker-compose.prod.yml exec -T postgres \
  pg_dump -U "$POSTGRES_USER" "$POSTGRES_DB" > backups/postgres_$(date +%Y%m%d_%H%M%S).sql
```

For staging, replace the compose file with `infra/docker-compose.staging.yml`.

Restore only into an intentionally selected environment:

```bash
docker compose -f infra/docker-compose.staging.yml exec -T postgres \
  psql -U "$POSTGRES_USER" "$POSTGRES_DB" < backups/postgres_TIMESTAMP.sql
```

## Redis

Redis is configured with append-only persistence. To create a copy, force a
background save and then copy the persisted files from the container:

```bash
docker compose -f infra/docker-compose.prod.yml exec redis redis-cli BGSAVE
docker compose -f infra/docker-compose.prod.yml cp redis:/data backups/redis_$(date +%Y%m%d_%H%M%S)
```

## Operations

- Store backups outside the application checkout after creating them.
- Keep production backups encrypted and access-controlled.
- Test restores in staging before relying on a backup procedure.
- Do not delete Docker volumes unless a deliberate data reset is approved.
