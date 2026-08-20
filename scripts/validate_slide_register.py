"""Validate the structural contract of a research-presentation slide register."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
import sys


REQUIRED = {
    "slide_id",
    "slide_role",
    "audience",
    "single_message",
    "visible_evidence",
    "source_status",
    "citation_location",
    "visual_encoding",
    "speaking_seconds",
    "expected_or_observed",
    "unresolved_limit",
    "visual_qa",
}
ROLES = {"title", "content", "questions", "references", "divider", "backup"}
STATES = {"expected", "observed", "mixed_explicit", "not_applicable"}
QA = {"not_run", "failed", "revision_required", "passed"}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("register", type=Path)
    parser.add_argument("--json-output", type=Path)
    parser.add_argument("--max-spoken-seconds", type=float)
    args = parser.parse_args()

    with args.register.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        fields = set(reader.fieldnames or [])
        rows = list(reader)

    issues = []
    missing = sorted(REQUIRED - fields)
    if missing:
        issues.append({"row": 1, "severity": "error", "code": "missing_columns", "detail": missing})
    total = 0.0
    if not missing:
        seen = set()
        for number, row in enumerate(rows, 2):
            sid = row["slide_id"].strip()
            if not sid or sid in seen:
                issues.append({"row": number, "severity": "error", "code": "invalid_slide_id", "detail": sid})
            seen.add(sid)
            role = row["slide_role"].strip().lower()
            if role not in ROLES:
                issues.append({"row": number, "severity": "error", "code": "invalid_role", "detail": role})
            for field in ["audience", "single_message", "source_status", "expected_or_observed", "visual_qa"]:
                if not row[field].strip():
                    issues.append({"row": number, "severity": "error", "code": "missing_field", "detail": field})
            if row["expected_or_observed"].strip().lower() not in STATES:
                issues.append({"row": number, "severity": "error", "code": "invalid_evidence_state", "detail": row["expected_or_observed"]})
            if row["visual_qa"].strip().lower() not in QA:
                issues.append({"row": number, "severity": "error", "code": "invalid_visual_qa", "detail": row["visual_qa"]})
            try:
                seconds = float(row["speaking_seconds"])
                if seconds < 0:
                    raise ValueError
                total += seconds
                if role == "content" and seconds == 0:
                    issues.append({"row": number, "severity": "warning", "code": "zero_time_content", "detail": sid})
            except ValueError:
                issues.append({"row": number, "severity": "error", "code": "invalid_speaking_seconds", "detail": row["speaking_seconds"]})
            if row["source_status"].strip().lower() not in {"project-generated", "none", "not applicable"} and not row["citation_location"].strip():
                issues.append({"row": number, "severity": "error", "code": "missing_citation_location", "detail": sid})
    if args.max_spoken_seconds is not None and total > args.max_spoken_seconds:
        issues.append({"row": 0, "severity": "error", "code": "time_budget_exceeded", "detail": {"total": total, "limit": args.max_spoken_seconds}})

    errors = sum(i["severity"] == "error" for i in issues)
    payload = {"register": str(args.register.resolve()), "rows": len(rows), "spoken_seconds": total, "errors": errors, "warnings": sum(i["severity"] == "warning" for i in issues), "passed": errors == 0, "scope": "structural slide-register validation only", "issues": issues}
    rendered = json.dumps(payload, indent=2, ensure_ascii=False)
    print(rendered)
    if args.json_output:
        args.json_output.parent.mkdir(parents=True, exist_ok=True)
        args.json_output.write_text(rendered + "\n", encoding="utf-8")
    return 0 if errors == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
