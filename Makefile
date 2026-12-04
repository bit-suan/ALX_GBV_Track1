.PHONY: help setup dev-up dev-down test test-api test-web lint kb-check hygiene migrate

help:
	@echo "Kelela Monorepo Commands"
	@echo "  make dev-up     Start local PostgreSQL (pgvector), FastAPI, and Vite via Docker Compose"
	@echo "  make dev-down   Stop local Docker Compose stack"
	@echo "  make test       Run all backend, frontend, KB, and hygiene checks"
	@echo "  make test-api   Run FastAPI pytest suite"
	@echo "  make test-web   Run frontend typecheck, lint, unit tests, and build"
	@echo "  make kb-check   Validate kb/ structure, source registry, and reviewed card schemas"
	@echo "  make hygiene    Verify no secrets, real data markers, or .env mismatches"
	@echo "  make migrate    Run Alembic database migrations inside apps/api"

dev-up:
	docker compose up --build

dev-down:
	docker compose down

test: test-api test-web kb-check hygiene

test-api:
	cd apps/api && uv run pytest

test-web:
	pnpm --filter @kelela/web typecheck
	pnpm --filter @kelela/web test
	pnpm --filter @kelela/web build

lint:
	cd apps/api && uv run ruff check .
	pnpm -r lint

kb-check:
	uv run python scripts/validate_kb.py

hygiene:
	uv run python scripts/check_repo_hygiene.py

migrate:
	cd apps/api && uv run alembic upgrade head
