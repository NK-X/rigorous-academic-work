"""Validate a figure-semantics register and its stated QA gates."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
import sys


REQUIRED_COLUMNS = {
    "figure_id",
    "research_question",
    "geometry",
    "why_not_simpler",
    "replication_unit",
    "aggregation",
    "colour_meaning",
    "marker_meaning",
    "fill_meaning",
    "line_meaning",
    "interval_meaning",
    "reference_line_meaning",
    "caption_location",
    "calculation_qa",
    "semantic_qa",
    "perceptual_qa",
    "reviewer_class",
    "unresolved_limit",
}

EXPLICIT_NONE = {"none", "not used", "not applicable", "n/a"}
VALID_QA = {"not_run", "failed", "revision_required", "passed"}
VALID_REVIEWERS = {"self_review", "context_separated_review", "independent_review", "blind_independent_review"}


def validate_row(row: dict[str, str], row_number: int) -> list[dict[str, object]]:
    issues: list[dict[str, object]] = []

    def add(severity: str, code: str, detail: str) -> None:
        issues.append(
            {
                "row": row_number,
                "figure_id": row.get("figure_id", ""),
                "severity": severity,
                "code": code,
                "detail": detail,
            }
        )

    for field in ["figure_id", "research_question", "geometry", "replication_unit", "aggregation", "caption_location"]:
        if not row.get(field, "").strip():
            add("error", "missing_core_field", f"Missing {field}")

    for field in [
        "colour_meaning",
        "marker_meaning",
        "fill_meaning",
        "line_meaning",
        "interval_meaning",
        "reference_line_meaning",
    ]:
        value = row.get(field, "").strip()
        if not value:
            add("error", "implicit_visual_encoding", f"{field} must be decoded or explicitly marked none/not used")

    geometry = row.get("geometry", "").strip().lower()
    if any(token in geometry for token in ["heatmap", "matrix", "network", "architecture", "profile", "sankey", "3d"]):
        why = row.get("why_not_simpler", "").strip().lower()
        if not why or why in EXPLICIT_NONE:
            add("error", "unjustified_specialised_geometry", "Specialised geometry requires a data- or decision-based reason")

    qa_values = {field: row.get(field, "").strip().lower() for field in ["calculation_qa", "semantic_qa", "perceptual_qa"]}
    for field, value in qa_values.items():
        if value not in VALID_QA:
            add("error", "invalid_qa_state", f"{field} must be one of {sorted(VALID_QA)}")

    reviewer = row.get("reviewer_class", "").strip().lower()
    if reviewer not in VALID_REVIEWERS:
        add("error", "invalid_reviewer_class", f"reviewer_class must be one of {sorted(VALID_REVIEWERS)}")

    if all(value == "passed" for value in qa_values.values()) and not reviewer:
        add("error", "unattributed_pass", "A full QA pass requires an explicit reviewer class")

    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("register", type=Path)
    parser.add_argument("--json-output", type=Path)
    args = parser.parse_args()

    with args.register.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        columns = set(reader.fieldnames or [])
        missing = sorted(REQUIRED_COLUMNS - columns)
        rows = list(reader)

    issues: list[dict[str, object]] = []
    if missing:
        issues.append({"row": 1, "figure_id": "", "severity": "error", "code": "missing_columns", "detail": missing})
    else:
        for number, row in enumerate(rows, start=2):
            issues.extend(validate_row(row, number))

    errors = sum(item["severity"] == "error" for item in issues)
    warnings = sum(item["severity"] == "warning" for item in issues)
    payload = {
        "register": str(args.register.resolve()),
        "scope": "semantic-register audit; not a perceptual experiment or independent scientific review",
        "rows": len(rows),
        "errors": errors,
        "warnings": warnings,
        "passed": errors == 0,
        "issues": issues,
    }
    rendered = json.dumps(payload, indent=2, ensure_ascii=False)
    print(rendered)
    if args.json_output:
        args.json_output.parent.mkdir(parents=True, exist_ok=True)
        args.json_output.write_text(rendered + "\n", encoding="utf-8")
    return 0 if errors == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
