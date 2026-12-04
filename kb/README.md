# Kelela Intelligence Knowledge Base (`kb/`)

This directory implements the governed RAG knowledge architecture specified in **SRS v3.0 Section 23**.

## Folder Structure (Section 23.8)

- `00_registry/` — Approved-source registry (`sources.json`). Sources pending verification cannot back published cards.
- `10_raw/` — Immutable raw source copies (never edited once ingested; binary/PDF downloads ignored in git).
- `20_extracted/` — Extracted text with tool/version metadata and page/section locators.
- `30_cards/{en,am,om,ti}/` — Human-authored, single-language, source-cited, versioned answer cards.
- `40_review/` — Practitioner, clinical, legal, and native-speaker back-translation review records.
- `50_eval/` — Versioned synthetic evaluation datasets (~300 items target across 4 languages, Section 23.7).
- `60_release/` — Signed-off release manifests for read-only runtime indexing.

## Non-Negotiable Rules (Section 23.9 & 23.10)

1. **Never** commit real survivor reports, case files, police or medical records, NGO case-management data, or identifiable narratives.
2. **Never** publish machine-translated safety-critical text without native-speaker + GBV-practitioner review and back-translation.
3. Health cards require clinician review; legal cards require legal review; child-protection content requires specialist review.
4. Public URL availability does not grant reuse permission; record explicit `license_terms` or `"Not established—verification required"`.
