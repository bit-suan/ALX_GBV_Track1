# Testing Plan & Release Gates (SRS Sections 12, 12.1 & 12.2)

## Implemented Baseline Suites
- **Backend (`apps/api/tests`):**
  - Security headers (`nosniff`, `DENY`, `no-referrer`, `no-store`) and `501` unimplemented contract honesty.
  - Emergency endpoint DB/AI independence and `FR-31` expiry/unverified hiding.
  - Canonical 9-state referral transition validation (all permitted transitions, missing consent rejection, cross-organisation rejection, admin bypass block, reason code enforcement).
  - Deterministic emergency-keyword routing (`en`, `am`, `om`, `ti`), PII stripping (`FR-52`), and output validator (`FR-50`).
- **Frontend (`apps/web/src/__tests__`):**
  - Persistent **Get help now** and **Leave this page quickly** controls (`FR-25`, `FR-02`).
  - Static emergency page hides unverified/expired numbers (`FR-31`) and displays non-monitoring disclaimer (`FR-30`).
- **Governance (`scripts/`):**
  - `validate_kb.py`: `kb/` layout, source verification gating, card metadata completeness.
  - `check_repo_hygiene.py`: `.env.example` parity, zero committed `.env` or secret patterns.

## Upcoming Release Gates (Section 12.2)
Before advancing beyond the prototype baseline, add integration and E2E gates for:
- Database-backed consent enforcement & atomic referral creation (`FR-53`)
- Cross-organisation isolation API penetration tests (`NFR-15`)
- Versioned ~300-item synthetic RAG evaluation (`0` critical unsafe outputs gate, Section 23.7)
- Playwright + `axe-core` WCAG 2.2 AA & low-end Android performance verification (`<= 3s` target, `NFR-22`, `NFR-24`)
