#!/usr/bin/env python3
"""Check repository hygiene: .env.example parity, no committed .env or hardcoded secrets."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_ENV_EXAMPLES = [
    ROOT / ".env.example",
    ROOT / "apps" / "api" / ".env.example",
    ROOT / "apps" / "web" / ".env.example",
]

SECRET_PATTERNS = [
    ("Private key block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("AWS Access Key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub Token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}\b")),
]

SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "dist", "__pycache__", ".pytest_cache"}


def main() -> int:
    errors: list[str] = []

    for env_example in REQUIRED_ENV_EXAMPLES:
        if not env_example.is_file():
            errors.append(f"Missing required template: {env_example.relative_to(ROOT)}")

    for path in ROOT.rglob("*"):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.is_file() and path.name == ".env":
            errors.append(f"Forbidden real .env file present in repo: {path.relative_to(ROOT)}")
        if path.is_file() and path.suffix in {".py", ".ts", ".tsx", ".js", ".yml", ".yaml", ".json", ".md"}:
            if path.name == "check_repo_hygiene.py":
                continue
            try:
                content = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            for label, pattern in SECRET_PATTERNS:
                if pattern.search(content):
                    errors.append(f"Potential {label} detected in {path.relative_to(ROOT)}")

    if errors:
        print("Repository hygiene check failed:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print("Repository hygiene check passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
