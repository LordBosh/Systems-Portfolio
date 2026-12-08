# Deployment runbook

## Pre-deployment

1. Confirm the host has a reserved LAN address.
2. Record the current application versions and backup status.
3. Review exposed ports and firewall rules.
4. Copy `.env.example` to `.env`; never commit secrets.

## Deploy and validate

```bash
docker compose pull
docker compose up -d
docker compose ps
python scripts/healthcheck.py http://localhost:8080
```

Confirm the reverse proxy responds, containers remain healthy, logs contain no repeating failures, and monitoring can reach the intended service.

## Update

1. Back up persistent volumes and configuration.
2. Record current image identifiers.
3. Pull and recreate one service at a time when practical.
4. Repeat functional and health checks.

## Rollback

1. Stop the affected service.
2. Restore the previous pinned image/configuration.
3. Restore data only when migration incompatibility requires it.
4. Start, validate, and document the reason for rollback.

