"""Validate a claim-evidence ledger without pretending to validate claim truth."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
import sys


REQUIRED_COLUMNS = {
    "claim_id",
    "exact_claim",
    "claim_type",
    "scope",
    "source_or_observation",
    "source_location_and_version",
    "source_identity_or_hash",
    "processing_or_calculation",
    "result_or_effect_in_original_units",
    "uncertainty_and_replication_unit",
    "epistemic_status",
    "plausible_alternative_or_falsifier",
    "allowed_manuscript_sections",
    "unresolved_issue",
}

OBSERVED = {"directly_observed", "reproducibly_derived"}
SUPPORTED = {"supported_inference"}
EXPLORATORY = {"exploratory_hypothesis", "speculation"}
UNSUPPORTED = {"unsupported", "untraceable", "contradicted"}


def normalise_sections(value: str) -> set[str]:
    return {part.strip().lower() for part in value.replace(";", "|").split("|") if part.strip()}


def validate_row(row: dict[str, str], row_number: int) -> list[dict[str, object]]:
    issues: list[dict[str, object]] = []

    def add(severity: str, code: str, detail: str) -> None:
        issues.append(
            {
                "row": row_number,
                "claim_id": row.get("claim_id", ""),
                "severity": severity,
                "code": code,
                "detail": detail,
            }
        )

    for field in ["claim_id", "exact_claim", "claim_type", "scope", "epistemic_status"]:
        if not row.get(field, "").strip():
            add("error", "missing_core_field", f"Missing {field}")

    status = row.get("epistemic_status", "").strip().lower()
    sections = normalise_sections(row.get("allowed_manuscript_sections", ""))
    source = row.get("source_or_observation", "").strip()
    location = row.get("source_location_and_version", "").strip()
    identity = row.get("source_identity_or_hash", "").strip()

    if status in OBSERVED | SUPPORTED and (not source or not location):
        add("error", "missing_traceable_source", "Observed or supported claims require a source and exact location/version")

    if status in OBSERVED | SUPPORTED and not identity:
        add(
            "error",
            "missing_source_identity",
            "Observed or supported claims require a hash, commit, DOI, immutable version or equivalent source identity",
        )

    if status in OBSERVED and not row.get("result_or_effect_in_original_units", "").strip():
        add("error", "missing_result", "Observed or derived claims require the result in original units or an explicit not-applicable value")

    if status in OBSERVED and not row.get("uncertainty_and_replication_unit", "").strip():
        add("error", "missing_uncertainty_unit", "Observed or derived claims require uncertainty and replication-unit information")

    if status in EXPLORATORY and sections & {"results", "abstract", "conclusion"}:
        add("error", "exploratory_section_overreach", "Exploratory hypotheses cannot be routed as Results, Abstract or Conclusion facts")

    if status in UNSUPPORTED and sections & {"results", "discussion", "abstract", "conclusion"}:
        add("error", "unsupported_section_overreach", "Unsupported claims cannot enter manuscript sections as facts")

    claim_type = row.get("claim_type", "").strip().lower()
    if claim_type in {"causal_claim", "mechanism_claim", "supported_interpretation"} and not row.get(
        "plausible_alternative_or_falsifier", ""
    ).strip():
        add("error", "missing_adversarial_check", "Interpretive, causal and mechanism claims require an alternative or falsifier")

    if status not in OBSERVED | SUPPORTED | EXPLORATORY | UNSUPPORTED | {"unresolved", "literature_fact", "methodological_fact"}:
        add("warning", "unknown_epistemic_status", f"Unrecognised epistemic status: {status}")

    if not sections:
        add("warning", "missing_section_route", "No allowed manuscript section is recorded")

    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", type=Path)
    parser.add_argument("--json-output", type=Path)
    args = parser.parse_args()

    with args.ledger.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        columns = set(reader.fieldnames or [])
        missing = sorted(REQUIRED_COLUMNS - columns)
        rows = list(reader)

    issues: list[dict[str, object]] = []
    if missing:
        issues.append({"row": 1, "claim_id": "", "severity": "error", "code": "missing_columns", "detail": missing})
    else:
        for number, row in enumerate(rows, start=2):
            issues.extend(validate_row(row, number))

    errors = sum(item["severity"] == "error" for item in issues)
    warnings = sum(item["severity"] == "warning" for item in issues)
    payload = {
        "ledger": str(args.ledger.resolve()),
        "scope": "schema and routing audit; not a truth or construct-validity certificate",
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
