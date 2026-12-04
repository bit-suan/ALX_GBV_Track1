# API Contracts (SRS Sections 8 & 8.1)

Base prefix: `/api/v1` (OpenAPI documentation served at `/docs` in local development).

| Group | Status | Purpose |
| --- | --- | --- |
| `GET /api/v1/health` | `IMPL` | Service health, synthetic-mode flag, and layer status |
| `GET /api/v1/emergency` | `IMPL` | Static verified emergency options (cacheable; DB/AI independent, `FR-26`–`FR-31`) |
| `POST /api/v1/assistant/query` | `IMPL` | Stateless safety-gated assistant endpoint (`FR-07`, `FR-49`–`FR-52`) |
| `POST /api/v1/referrals/validate-transition` | `IMPL` | Canonical 9-state referral transition validator (`FR-54`–`FR-56`) |
| `/api/v1/auth/*` | `FUT` | Provider & admin authentication (`FR-17`, `NFR-04`) |
| `/api/v1/organisations/*` | `FUT` | Organisation verification & staff management (`FR-46`, `NFR-15`) |
| `/api/v1/services/*` | `FUT` | Verified directory listing & 90-day expiry enforcement (`FR-11`, `FR-20`) |
| `/api/v1/consents/*` | `FUT` | Purpose-specific versioned consent create/withdraw (`FR-13`, `FR-53`, `FR-57`) |
| `/api/v1/cards/*` & `/api/v1/knowledge/*` | `FUT` | Governed knowledge sources & reviewed card workflows (`FR-23`, Section 23.10) |
| `/api/v1/admin/analytics` | `FUT` | Broad-category aggregates with small-cell suppression `>= 10` (`FR-22`) |
| `/api/v1/audit` | `FUT` | Restricted narrative-free audit trail (`FR-21`) |
