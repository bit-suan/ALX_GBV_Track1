## Summary

- What does this change do?
- Related SRS requirement ID(s) (e.g. `FR-53`, `NFR-15`):
- Implementation status label (`IMPL` | `SIM` | `FUT` | `PARTNER`):

## Safety, Privacy & SRS Gate Checklist

- [ ] **Synthetic data only:** No real survivor records, narratives, police/clinical files, or PII are included.
- [ ] **No unverified claims:** No new unverified emergency numbers, unapproved integrations, or claims of rescue/monitoring/100% anonymity.
- [ ] **Data minimisation & logging:** No prompts, answer text, phone numbers, or referral payloads are logged (NFR-18).
- [ ] **Tenant isolation & consent:** Provider changes enforce organisation scope on the server (NFR-15) and consent checks before referrals (FR-53).
- [ ] **Accessibility & localisation:** UI changes preserve WCAG 2.2 AA (`>=44px` primary targets, keyboard/focus-visible) and externalised strings (NFR-07, NFR-12).
- [ ] **Tests passing:** Backend (`pytest`, `ruff`), frontend (`typecheck`, `lint`, `test`, `build`), and `validate_kb.py` pass locally.
