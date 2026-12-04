# Deployment & Data Residency Guide (SRS Section 13 & NFR-13)

## Environment Variables
Templates are provided at:
- `.env.example` (root Docker Compose)
- `apps/api/.env.example`
- `apps/web/.env.example`

Never commit `.env` files, API keys, or cryptographic secrets.

## Local Development Stack
`docker-compose.yml` starts:
1. `db` (`pgvector/pgvector:pg16`, bound to `127.0.0.1:5432`)
2. `api` (`apps/api`, FastAPI + Uvicorn on `127.0.0.1:8000`)
3. `web` (`apps/web`, Vite dev server on `127.0.0.1:5173`)

## Production & Pilot Requirements (NFR-13, Section 7.2)
- **Hackathon / Prototype:** Synthetic data only on any host outside Ethiopia.
- **Controlled Pilot / Real Data:** Must undergo legal review against Ethiopia's Personal Data Protection Proclamation (Proclamation No. 1321/2024) for local storage, cross-border transfer restrictions, and consent/breach obligations before any real data is collected.
- **Transport & DB:** Enforce HTTPS/TLS, restrict database network access, run Alembic migrations cleanly, and enable encrypted, restore-tested backups (`NFR-20`).
