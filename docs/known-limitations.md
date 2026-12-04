# Known Limitations & Open Decisions (SRS Sections 14 & 20.2)

## Current Prototype Limitations
1. **Synthetic data only:** All sample cards, providers, and test scenarios are fictional.
2. **Emergency numbers pending independent verification:** Per `FR-31` and Section 24.1, conflicting emergency numbers (`991`/`911`, `907`, `939`, single-source facility lines) remain hidden until verified with Federal Police and health authorities. `7711` operating hours also require confirmation.
3. **Database & auth workflows not yet wired:** SQLAlchemy models and Alembic config are scaffolded; persistence, Argon2id/MFA auth, and encrypted referral payloads are tracked as `FUT`.
4. **External integrations deferred (`PARTNER`):** Live USSD/SMS, real email/SMS provider alerts, trusted-contact alerts, live GBVIMS+/Primero integration, and operational minor pathways remain out of scope pending partner agreements and legal/clinical/child-protection reviews.
5. **Localisation review status:** `English` UI scaffold is marked `reviewed` for prototype structure; `አማርኛ`, `Afaan Oromoo`, and `ትግርኛ` remain `draft translation` until native-speaker + GBV-practitioner review and back-translation (`FR-01`, `NFR-12`).
6. **AI providers:** External generation (`Addis AI` / English LLM) is disabled by default until written retention, hosting, and training-exclusion terms are confirmed.
