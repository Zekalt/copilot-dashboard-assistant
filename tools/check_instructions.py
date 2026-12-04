"""Check the agent instruction files before pasting them into the agent builder.

- each file must fit the 8,000-character instructions limit
- the answer rules and the dictionary markers must be present
- no e-mail address except the placeholder, no long dashes

Usage: python tools/check_instructions.py
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
LIMIT = 8000
REQUIRED = [
    "Answer ONLY from the DATA DICTIONARY",
    "This is not in the dashboard documentation yet.",
    "Never invent numbers",
    "Format: direct answer; Where (Page > Visual); Source; Calculation; Notes.",
    "=== DATA DICTIONARY:",
    "=== END ===",
]
ALLOWED_EMAIL = "data.team@example.edu"


def check(path: pathlib.Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    problems = []
    if len(text) > LIMIT:
        problems.append(f"{len(text):,} characters, over the {LIMIT:,} limit")
    problems += [f"missing: {r}" for r in REQUIRED if r not in text]
    problems += [f"e-mail address: {e}" for e in re.findall(r"[\w.+-]+@[\w-]+\.[\w.]+", text) if e != ALLOWED_EMAIL]
    if any(c in text for c in "–—"):
        problems.append("long dash found")
    return problems


def main() -> int:
    failed = 0
    for path in sorted((ROOT / "agent").glob("instructions_*.txt")):
        problems = check(path)
        size = len(path.read_text(encoding="utf-8"))
        print(f"{path.name}: {size:,}/{LIMIT:,} characters -> {'OK' if not problems else 'FIX'}")
        for p in problems:
            print(f"  - {p}")
        failed += bool(problems)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
