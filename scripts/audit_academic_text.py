#!/usr/bin/env python3
"""Flag common Academic English and reporting risks without editing the source."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


CHECKS = {
    "first-person": re.compile(r"\b(?:I|we|We|me|my|mine|our|ours|us)\b"),
    "generic-personal-pronoun": re.compile(
        r"\b(?:he|He|him|Him|his|His|she|She|her|Her|hers|Hers|they|They|them|Them|their|Their|theirs|Theirs)\b"
    ),
    "contraction": re.compile(
        r"\b(?:can't|cannot've|couldn't|didn't|doesn't|don't|hadn't|hasn't|haven't|isn't|mustn't|shan't|shouldn't|wasn't|weren't|won't|wouldn't|I'm|we're|they're|it's|that's|there's|I've|we've|they've|I'll|we'll|they'll)\b",
        re.IGNORECASE,
    ),
    "promotional-or-overcertain": re.compile(
        r"\b(?:obviously|clearly|undoubtedly|unquestionably|groundbreaking|revolutionary|proves?)\b",
        re.IGNORECASE,
    ),
    "citation-placeholder": re.compile(
        r"\[(?:citation needed|source needed)\]|\b(?:TODO|TBC|INSERT CITATION)\b",
        re.IGNORECASE,
    ),
    "zero-p-value": re.compile(r"\bp\s*[=<]\s*0\.000\b", re.IGNORECASE),
    "american-spelling": re.compile(
        r"\b(?:analyze|analyzed|analyzing|behavior|behaviors|color|colors|centered|modeling|normalize|normalized|optimization|optimize|optimized)\b",
        re.IGNORECASE,
    ),
}


def audit(path: Path) -> list[tuple[int, str, str]]:
    findings: list[tuple[int, str, str]] = []
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        for label, pattern in CHECKS.items():
            if pattern.search(line):
                findings.append((line_number, label, line.strip()))
        stripped = line.strip()
        if stripped.endswith("?") and not stripped.startswith(("#", "|")):
            findings.append((line_number, "possible-rhetorical-question", stripped))
    return findings


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args()

    total = 0
    for path in args.files:
        findings = audit(path)
        print(f"{path}: {len(findings)} advisory finding(s)")
        for line_number, label, line in findings:
            print(f"  {line_number}: [{label}] {line}")
        total += len(findings)
    print(f"Total advisory findings: {total}")


if __name__ == "__main__":
    main()
