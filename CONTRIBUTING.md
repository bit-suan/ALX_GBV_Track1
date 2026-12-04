# Contributing to Kelela

Thank you for contributing to Kelela. Because this platform touches safety-critical gender-based violence (GBV) workflows, every contribution must uphold the safety, privacy, and honesty boundaries defined in **SRS v3.0**.

## Core Rules

1. **Synthetic data only:** Never commit real survivor stories, case files, police/medical records, real phone numbers of individuals, or identifiable test fixtures.
2. **Never claim unverified safety or live integrations:** Clearly label capabilities as `IMPL`, `SIM`, `FUT`, or `PARTNER`. Never copy-paste unverified emergency numbers into production views (`FR-31`).
3. **No sensitive logging:** Never log request bodies, survivor prompts, assistant answers, phone numbers, or referral payloads (`NFR-18`).
4. **Accessibility & localisation:** All user-facing text must be externalisable (`NFR-12`). Primary controls must meet WCAG 2.2 AA (`>= 44px` touch target, keyboard operable, visible focus indicator, no reliance on colour alone) (`NFR-07`).
5. **Respect stage gates:** Features requiring clinical, legal, child-protection, or telecom partner approval remain `FUT` / `PARTNER` until their gate in [stage-gates.md](file:///c:/Users/hp/Documents/GBV/docs/stage-gates.md) is satisfied.

## Development Workflow

1. Create a feature branch from `main`.
2. Run all checks locally before opening a pull request:
   - `cd apps/api && uv run ruff check . && uv run pytest`
   - `pnpm typecheck && pnpm lint && pnpm test && pnpm build`
   - `uv run python scripts/validate_kb.py && uv run python scripts/check_repo_hygiene.py`
3. Complete the safety checklist in the Pull Request template.
