#!/usr/bin/env python3
"""Offline checks for the Men's Shed project documentation contract."""

from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
MARKDOWN_LINK = re.compile(r"!?(?:\[[^\]]*\])\((<[^>]+>|[^\s)]+)(?:\s+[^)]*)?\)")
INLINE_CODE = re.compile(r"(?<!`)\`+[^\n]*?\`+(?!`)")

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


def markdown_without_code(content: str) -> str:
    """Remove fenced and inline code so examples are not treated as live links."""
    output = []
    fence_char = None
    fence_length = 0

    for line in content.splitlines():
        stripped = line.lstrip()
        fence = re.match(r"(`{3,}|~{3,})", stripped)
        if fence:
            marker = fence.group(1)
            if fence_char is None:
                fence_char = marker[0]
                fence_length = len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_length:
                fence_char = None
                fence_length = 0
            output.append("")
            continue
        if fence_char is None:
            output.append(INLINE_CODE.sub("", line))
        else:
            output.append("")
    return "\n".join(output)


def local_link_target(raw_target: str) -> str | None:
    """Return a decoded local path, or None for external and fragment-only links."""
    target = raw_target.strip()
    if target.startswith("<") and target.endswith(">"):
        target = target[1:-1]
    parsed = urlsplit(target)
    if parsed.scheme or parsed.netloc or not parsed.path:
        return None
    return unquote(parsed.path)


def is_within_root(candidate: Path, root: Path = ROOT) -> bool:
    """Return whether a resolved link target stays inside the repository."""
    try:
        candidate.resolve().relative_to(root.resolve())
        return True
    except ValueError:
        return False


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
        content = markdown_without_code(path.read_text(encoding="utf-8"))
        for raw_target in MARKDOWN_LINK.findall(content):
            target = local_link_target(raw_target)
            if target is None:
                continue
            candidate = (path.parent / target).resolve()
            if not is_within_root(candidate):
                fail(f"local Markdown link escapes repository root in {path.relative_to(ROOT)}: {target}")
                errors += 1
            elif not candidate.exists():
                fail(f"broken local Markdown link in {path.relative_to(ROOT)}: {target}")
                errors += 1

    if errors:
        print(f"Documentation validation failed: {errors} issue(s).")
        return 1
    print(f"Documentation validation passed ({len(markdown_files)} Markdown files).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
