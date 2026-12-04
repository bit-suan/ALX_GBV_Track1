# Kelela Architecture (SRS v3.0)

Kelela is structured as three connected layers inside a single monorepo (`apps/web`, `packages/ui`, `apps/api`, `kb/`).

## 1. Kelela Access (`apps/web/src/access`)
- **Purpose:** Anonymous, discreet, mobile-first survivor entry.
- **Key Controls:**
  - Persistent **Get help now** (`FR-25`) and **Leave this page quickly** (`FR-02`) controls.
  - Static emergency page served independently of AI and database (`FR-26`–`FR-31`).
  - Four-language UI (`en`, `am`, `om`, `ti`) marking each language as `reviewed` or `draft translation` (`FR-01`).
  - USSD/SMS simulator clearly labelled `[SIM]` (`FR-16`).

## 2. Kelela Connect (`apps/web/src/connect` + `apps/api`)
- **Purpose:** Provider and programme administrator workspaces behind a hard security boundary.
- **Key Controls:**
  - Purpose-specific versioned consent records (`FR-13`, `FR-53`) with field allow-lists (`FR-38`).
  - Canonical 9-state referral state machine (`Draft`, `Consent Pending`, `Submitted`, `Acknowledged`, `Accepted`, `Declined`, `In Progress`, `Closed`, `Cancelled`) (`FR-54`–`FR-57`, Section 21.2).
  - Server-side organisation isolation (`NFR-15`) and narrative-free audit events (`FR-21`, `NFR-18`).

## 3. Kelela Intelligence (`kb/` + `apps/api/app/intelligence`)
- **Purpose:** Governed cards-first retrieval and safety gateway.
- **Key Controls:**
  - Deterministic emergency-keyword routing in all four languages runs before any model call (`FR-07`).
  - Identifier stripping (`FR-52`) and stateless processing with zero prompt/answer persistence (`FR-49`).
  - Strict output validator (`FR-50`) rejecting uncited cards, unverified phone numbers/URLs/articles, risk scores, or unsafe advice.
