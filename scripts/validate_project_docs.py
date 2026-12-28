#!/usr/bin/env python3
"""Offline checks for the Men's Shed project documentation contract."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MARKDOWN_LINK = re.compile(r"!?[\[][^\]]*[\]]\(([^)]+)\)")
REQUIRED = {
    "docs/GOVERNANCE-AND-SAFEGUARDS.md": [
        "authorized members",
        "informed permission",
        "private records",
        "human review",
    ],
    "docs/DRIPA-AND-ACCESSIBILITY-INTEGRATION.md": [
        "offline, source-attributed policy-reference catalogue",
        "Do not use this repository or FSA output to make legal conclusions",
        "or infer identity, Nation membership, consent",
        "disability accessibility",
        "cultural material",
        "Fair compensation and recognition",
    ],
    "docs/ROADMAP.md": [
        "Exit condition",
        "must not autonomously contact",
    ],
}


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)


def main() -> int:
    errors = 0
    markdown_files = sorted(ROOT.rglob("*.md"))

    for relative, phrases in REQUIRED.items():
        path = ROOT / relative
        if not path.is_file():
            fail(f"required document missing: {relative}")
            errors += 1
            continue
        content = path.read_text(encoding="utf-8").casefold()
        for phrase in phrases:
            if phrase.casefold() not in content:
                fail(f"{relative} is missing required safeguard phrase: {phrase}")
                errors += 1

    for path in markdown_files:
        content = path.read_text(encoding="utf-8")
        for target in MARKDOWN_LINK.findall(content):
            target = target.strip()
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1]
            target = target.split("#", 1)[0]
            if not target or target.startswith(("http://", "https://", "mailto:", "tel:")):
                continue
            candidate = (path.parent / target).resolve()
            if not candidate.exists():
                fail(f"broken local Markdown link in {path.relative_to(ROOT)}: {target}")
                errors += 1

    if errors:
        print(f"Documentation validation failed: {errors} issue(s).")
        return 1
    print(f"Documentation validation passed ({len(markdown_files)} Markdown files).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
