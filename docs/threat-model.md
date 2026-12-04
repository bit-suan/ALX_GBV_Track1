# Threat Model & Non-Negotiable Boundaries (SRS Sections 10 & 10.1)

## Primary Threats & Controls

1. **Shared or abusive device access**
   - Neutral `<title>`, no notifications/sound/vibration, `sessionStorage`-only state, **Leave this page quickly** (`FR-02`).
   - Honest warning (`NFR-25`): quick exit cannot erase browser history, screenshots, network records, or telecom logs.
2. **Cross-organisation data leakage**
   - Server-side `organisation_id` scoping on all provider queries and state transitions (`NFR-15`).
3. **Account compromise / insider misuse**
   - Argon2id password hashing, `Secure`/`HttpOnly`/`SameSite` cookies, CSRF protection, MFA (`P1`), short session expiry, narrative-free audit trail (`NFR-04`, `NFR-17`, `FR-21`).
4. **Stale or conflicting emergency numbers**
   - Strict verification gate (`FR-31`): unverified or expired numbers are hidden and replaced by generic instructions.
5. **Prompt injection & poisoned knowledge sources**
   - User text and retrieved cards are untrusted data; model tool calls disabled; approved-source registry (`kb/00_registry/sources.json`); deterministic emergency rules run first (`FR-07`, `FR-50`, Section 23.5).
6. **Re-identification & sensitive logs**
   - Log redaction filter (`NFR-18`), no prompt/narrative storage (`NFR-02`), aggregate analytics suppression threshold `>= 10` (`FR-22`).

## Explicit Prohibitions (Section 10.1)
- No monetisation, advertising SDKs, or training general models on survivor activity.
- No automated survivor risk scoring or AI-based clinical, legal, or safeguarding decisions.
- Never claim 100% privacy, untraceability, guaranteed rescue, or emergency monitoring (`NFR-14`).
