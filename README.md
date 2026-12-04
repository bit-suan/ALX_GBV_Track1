# Kelela

**From Seeking Help to Reaching Support, on Her Terms.**

Kelela is a survivor-controlled gender-based violence (GBV) information-access and support-coordination platform designed for women and girls in Ethiopia. Built on **SRS v3.0**, it separates anonymous, static emergency access from optional, consent-scoped referrals and governed multilingual knowledge cards.

> **Important Scope & Safety Notice (Prototype Stage)**
>
> - This repository is currently in the **Hackathon Prototype** stage (`synthetic data only`).
> - **Kelela does not** monitor, track, dispatch emergency services, or contact anyone on a user's behalf.
> - A referral is a survivor-approved request, never a guarantee of acceptance, rescue, or confidentiality.
> - Real survivor narratives, police/clinical files, or NGO case-management records must **never** be committed to or processed by this prototype.

---

## Architecture Overview

Kelela is organised as three connected product layers inside a single monorepo:

1. **Kelela Access (`apps/web/src/access`)** — Mobile-first, anonymous survivor-facing web experience featuring discreet entry, a neutral page title, persistent **Get help now** and **Leave this page quickly** controls, four-language selection (`English`, `አማርኛ`, `Afaan Oromoo`, `ትግርኛ`), static emergency options independent of AI/database, and a clearly labelled USSD/SMS simulator (`SIM`).
2. **Kelela Connect (`apps/web/src/connect` + `apps/api`)** — Provider and programme administrator workspace separated by a hard access boundary, backend-enforced purpose-specific consent (`FR-53`), a canonical 9-state referral state machine (`FR-54`–`FR-57`), organisation-level isolation (`NFR-15`), and narrative-free audit logging (`FR-21`).
3. **Kelela Intelligence (`kb/` + `apps/api/app/intelligence`)** — Governed knowledge base (`00_registry` through `60_release`), deterministic emergency-keyword routing (`FR-07`), identifier stripping (`FR-52`), and a strict cards-first output validator (`FR-50`).

```text
kelela/
├── .github/
│   ├── workflows/
│   │   ├── ci.yml                # Backend, Frontend, KB validation, Hygiene, Docker Compose config
│   │   └── security.yml          # Bandit static analysis & workspace dependency audit
│   ├── ISSUE_TEMPLATE/
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── dependabot.yml
├── apps/
│   ├── api/                      # Python 3.12 + FastAPI + SQLAlchemy + Alembic + pgvector
│   └── web/                      # React 19 + TypeScript + Vite (Access & Connect route groups)
├── packages/
│   └── ui/                       # Shared WCAG 2.2 AA UI primitives (>=44px targets, honest badges)
├── kb/                           # Governed knowledge base (Section 23.8 folder layout)
│   ├── 00_registry/              # Source registry with verification status & license metadata
│   ├── 10_raw/                   # Immutable raw source copies (gitignored binaries)
│   ├── 20_extracted/             # Extracted text with locators
│   ├── 30_cards/{en,am,om,ti}/   # Versioned, reviewed single-language answer cards
│   ├── 40_review/                # Practitioner / clinician / legal / translator sign-offs
│   ├── 50_eval/                  # Synthetic evaluation sets (0 critical unsafe outputs gate)
│   └── 60_release/               # Read-only runtime release manifests
├── docs/                         # Architecture, stage gates, threat model, API, testing & deployment
├── scripts/                      # CI checks for KB governance & secret/PII hygiene
├── docker-compose.yml            # PostgreSQL (pgvector:pg16), FastAPI API, Vite web app
├── Makefile                      # Unified developer commands
└── .env.example                  # Environment template (no secrets committed)
```

---

## Implementation Status (SRS Section 1.4)

| Capability | Layer | Status | Notes |
| --- | --- | --- | --- |
| Static emergency pathway & verified-number expiry gate (`FR-25`–`FR-31`) | Access / API | `IMPL` | Works without DB or AI; hides unverified/expired numbers (`991`, `907` hidden pending verification) |
| Discreet entry, neutral title & quick exit (`FR-02`, `FR-03`) | Access | `IMPL` | Clears `sessionStorage`, replaces tab location, states device trace limitations |
| Canonical 9-state referral transition validator (`FR-54`–`FR-57`) | Connect / API | `IMPL` | Enforces actor, tenant scope, consent precondition & reason codes |
| Deterministic emergency rules, PII stripping & output validator (`FR-07`, `FR-50`, `FR-52`) | Intelligence | `IMPL` | Covers `en`, `am`, `om`, `ti` emergency phrases before any model call |
| USSD / SMS text menu (`FR-16`) | Access | `SIM` | Simulation only; notes telecom operator logging risks |
| Database persistence for referrals, consents, directory & auth (`FR-11`, `FR-17`–`FR-22`, `FR-53`) | Connect / API | `FUT` | SQLAlchemy models & OpenAPI contract endpoints scaffolded (`501` until DB workflows & tests land) |
| Live USSD/SMS, real email/SMS alerts, Ethiopian hosting & partner integrations | External | `PARTNER` | Blocked on operator agreements, legal review (Proclamation 1321/2024) & Stage Gates |

---

## Quick Start

### Prerequisites

- **Python 3.12+** and [`uv`](https://docs.astral.sh/uv/)
- **Node.js 22+** and [`pnpm`](https://pnpm.io/) (`v10+`)
- **Docker & Docker Compose** (for PostgreSQL + `pgvector` and full-stack container development)

### 1. Configure Environment

```bash
cp .env.example .env
cp apps/api/.env.example apps/api/.env
cp apps/web/.env.example apps/web/.env
```

Never commit `.env` files or place real keys/PII inside any repository file.

### 2. Run via Docker Compose

```bash
docker compose up --build
```

- **Kelela Access / Web:** http://localhost:5173
- **Kelela API (OpenAPI docs):** http://localhost:8000/docs
- **PostgreSQL (`pgvector:pg16`):** `127.0.0.1:5432`

### 3. Run Locally Without Docker

#### Backend (`apps/api`)

```bash
cd apps/api
uv sync --dev
uv run ruff check .
uv run pytest -v
uv run uvicorn app.main:app --reload
```

#### Frontend (`apps/web` + `packages/ui`)

```bash
pnpm install
pnpm typecheck
pnpm lint
pnpm test
pnpm build
pnpm dev:web
```

#### Governance & Hygiene Checks

```bash
uv run python scripts/validate_kb.py
uv run python scripts/check_repo_hygiene.py
```

---

## CI/CD & Quality Gates

GitHub Actions workflows in [`.github/workflows/`](file:///c:/Users/hp/Documents/GBV/.github/workflows/) run automatically on pushes and pull requests to `main`:

- **[`ci.yml`](file:///c:/Users/hp/Documents/GBV/.github/workflows/ci.yml)**:
  - **Backend:** Ruff lint check + `pytest` suite (security headers, static emergency independence, 9-state referral machine, emergency keyword routing, PII minimisation, output validator).
  - **Frontend:** TypeScript `tsc -b` typecheck, ESLint, Vitest + Testing Library unit tests, and Vite production build.
  - **Knowledge Base & Hygiene:** `validate_kb.py` (enforces `kb/` schema and blocks unverified sources from being marked approved) + `check_repo_hygiene.py` (blocks committed `.env` or secret patterns).
  - **Containers:** Validates `docker-compose.yml` configuration.
- **[`security.yml`](file:///c:/Users/hp/Documents/GBV/.github/workflows/security.yml)**:
  - Runs **Bandit** static security analysis on `apps/api/app` and `pnpm audit --audit-level=high` weekly and on every PR.

---

## Documentation Index

- [Architecture & Product Layers](file:///c:/Users/hp/Documents/GBV/docs/architecture.md)
- [Stage Gates & External Dependencies](file:///c:/Users/hp/Documents/GBV/docs/stage-gates.md)
- [Threat Model & Non-Negotiable Boundaries](file:///c:/Users/hp/Documents/GBV/docs/threat-model.md)
- [API Contracts](file:///c:/Users/hp/Documents/GBV/docs/api-contracts.md)
- [Testing Plan & Acceptance Criteria](file:///c:/Users/hp/Documents/GBV/docs/testing-plan.md)
- [Deployment & Ethiopian Data Residency](file:///c:/Users/hp/Documents/GBV/docs/deployment.md)
- [Known Limitations & Open Decisions](file:///c:/Users/hp/Documents/GBV/docs/known-limitations.md)
- [Knowledge Base Governance](file:///c:/Users/hp/Documents/GBV/kb/README.md)
- [Contributing Guidelines](file:///c:/Users/hp/Documents/GBV/CONTRIBUTING.md)
- [Security Policy](file:///c:/Users/hp/Documents/GBV/SECURITY.md)

---

## Status

Aligned to **Kelela SRS Version 3.0** (Draft for team review, 3 December 2026) — BRUH-Enat Women's Tech Innovation Hackathon 2026, Track 1.
