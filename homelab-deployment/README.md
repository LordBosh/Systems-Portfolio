# Homelab Network and Software Deployment

A safe, reproducible deployment pattern for self-hosted portfolio applications. It documents network segmentation, Docker Compose services, health checks, reverse proxying, backups, monitoring, and rollback.

## Browser demo

Run `python -m pip install -r requirements.txt`, then `python app.py`, and open `http://127.0.0.1:5004`. The dashboard probes the configured services every 15 seconds.

## Architecture

```mermaid
flowchart TD
    USER[Trusted LAN Client] --> PROXY[Caddy Reverse Proxy]
    PROXY --> APP[Demo Application]
    MON[Uptime Monitor] --> APP
    APP --> DATA[(Persistent Data)]
```

## Included

- `compose.yml` - demo application, Caddy reverse proxy, and Uptime Kuma
- `Caddyfile` - local HTTP reverse proxy example
- `.env.example` - non-secret configuration template
- `docs/deployment-runbook.md` - deploy, validate, back up, update, and roll back
- `scripts/healthcheck.py` - dependency-free HTTP health check
- `tests/test_healthcheck.py` - unit test using a local temporary server

## Start

```bash
cp .env.example .env
docker compose up -d
docker compose ps
python scripts/healthcheck.py http://localhost:8080
python -m unittest discover -s tests -v
```

Do not expose administrative services directly to the internet. Use strong authentication, timely updates, backups, and a VPN for remote administration.

