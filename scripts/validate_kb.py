#!/usr/bin/env python3
"""Validate Kelela Knowledge Base structure and governance invariants (SRS Section 23.8 & 23.10)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KB_DIR = ROOT / "kb"

REQUIRED_DIRS = [
    KB_DIR / "00_registry",
    KB_DIR / "10_raw",
    KB_DIR / "20_extracted",
    KB_DIR / "30_cards" / "en",
    KB_DIR / "30_cards" / "am",
    KB_DIR / "30_cards" / "om",
    KB_DIR / "30_cards" / "ti",
    KB_DIR / "40_review",
    KB_DIR / "50_eval",
    KB_DIR / "60_release",
]

REQUIRED_SOURCE_FIELDS = {
    "source_id",
    "issuing_organisation",
    "title",
    "source_tier",
    "jurisdiction",
    "language",
    "license_terms",
    "verification_status",
}

REQUIRED_CARD_FIELDS = {
    "card_id",
    "version",
    "language",
    "collection",
    "risk_tier",
    "status",
    "title",
    "body",
    "source_id",
    "source_locator",
    "owner",
    "reviewers",
    "expires_on",
}


def main() -> int:
    errors: list[str] = []

    for directory in REQUIRED_DIRS:
        if not directory.is_dir():
            errors.append(f"Missing required KB directory: {directory.relative_to(ROOT)}")

    registry_path = KB_DIR / "00_registry" / "sources.json"
    if not registry_path.is_file():
        errors.append("Missing kb/00_registry/sources.json")
        print("\n".join(errors), file=sys.stderr)
        return 1

    registry = json.loads(registry_path.read_text(encoding="utf-8"))
    sources = {s["source_id"]: s for s in registry.get("sources", []) if "source_id" in s}

    for src in registry.get("sources", []):
        missing = REQUIRED_SOURCE_FIELDS - set(src.keys())
        if missing:
            errors.append(f"Source {src.get('source_id', '?')} missing fields: {sorted(missing)}")

    for lang_dir in (KB_DIR / "30_cards").iterdir():
        if not lang_dir.is_dir():
            continue
        for card_file in sorted(lang_dir.glob("*.json")):
            card = json.loads(card_file.read_text(encoding="utf-8"))
            missing = REQUIRED_CARD_FIELDS - set(card.keys())
            if missing:
                errors.append(f"{card_file.relative_to(ROOT)} missing fields: {sorted(missing)}")
                continue

            if card["language"] != lang_dir.name:
                errors.append(
                    f"{card_file.relative_to(ROOT)} language '{card['language']}' "
                    f"does not match folder '{lang_dir.name}'"
                )

            source_id = card["source_id"]
            if source_id not in sources:
                errors.append(
                    f"{card_file.relative_to(ROOT)} references unknown source_id '{source_id}'"
                )
            elif card["status"] == "approved":
                src = sources[source_id]
                if "pending" in src["verification_status"].lower():
                    errors.append(
                        f"{card_file.relative_to(ROOT)} cannot be 'approved' while source "
                        f"'{source_id}' is '{src['verification_status']}'"
                    )
                if not card.get("last_verified_date"):
                    errors.append(
                        f"{card_file.relative_to(ROOT)} is 'approved' without last_verified_date"
                    )

    if errors:
        print("KB validation failed:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"KB validation passed ({len(sources)} registry sources checked).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
