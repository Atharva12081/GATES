"""Verify the additive GATES-ACT final-defense package without changing canonical assets."""

from __future__ import annotations

import hashlib
import json
import subprocess
import zipfile
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

REPO = Path(__file__).resolve().parents[1]
PACKAGE = REPO / "defense_2026_10_30"
DEMO = PACKAGE / "LIVE_DEMO"
MANIFEST = REPO / "artifacts/act/release_readiness/RELEASE_MANIFEST.json"
RECEIPT = PACKAGE / "PACKAGE_VERIFICATION.json"

REQUIRED = [
    "README.md",
    "FINALIST_SCORE_AUDIT.md",
    "FIRST_PLACE_IMPROVEMENT_REPORT.md",
    "FINAL_DEFENSE_DECK.pptx",
    "FINAL_DEFENSE_DECK.pdf",
    "DECK_VALIDATION.json",
    "build_deck.mjs",
    "PRESENTATION_SCRIPT.md",
    "JUDGE_QA.md",
    "INTEGRITY_REPORT.md",
    "FINAL_READINESS.md",
    "LIVE_DEMO/index.html",
    "LIVE_DEMO/styles.css",
    "LIVE_DEMO/app.js",
    "LIVE_DEMO/data.json",
    "LIVE_DEMO/demo_success.png",
    "LIVE_DEMO/demo_failure.png",
]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def check(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> None:
    before = sha256(DEMO / "data.json")
    subprocess.run(
        ["uv", "run", "python", str(DEMO / "build_demo_data.py")],
        cwd=REPO,
        check=True,
    )
    after = sha256(DEMO / "data.json")
    check(before == after, "Demo bundle changed after deterministic rebuild")

    data = load_json(DEMO / "data.json")
    headline = data["headline"]
    pooled = headline["pooled_group_weighted"]
    stopping = headline["stopping"]
    cases = {case["id"]: case for case in data["cases"]}

    check(headline["evaluation_groups"] == 76, "Headline group count drifted")
    check(abs(pooled["effect_recall"] - 0.9786829582838932) < 1e-15, "Recall drifted")
    check(abs(pooled["effect_precision"] - 0.3204025262340859) < 1e-15, "Precision drifted")
    check(abs(pooled["nrmse"] - 0.3344825508064703) < 1e-15, "NRMSE drifted")
    check(stopping["candidate_validation_stops"] == 3, "Stopping count drifted")
    check(stopping["candidate_unsafe_stops"] == 2, "Unsafe-stop count drifted")
    check(stopping["authorized"] is False, "Stopping unexpectedly authorized")
    check(stopping["released_action"] == "COMPLETE_OR_ABSTAIN", "Release action drifted")
    check(stopping["actual_session_savings"] == 0.0, "Session-savings claim drifted")

    check(
        cases["success"]["run_id"] == "TIP::AllData_SA3_NoDNTRef.csv::MW1008-42::TCEP",
        "Deterministic success case drifted",
    )
    check(
        cases["failure"]["run_id"] == "BROWN::MW1007-38::Domoic Acid",
        "Deterministic failure case drifted",
    )
    check(
        cases["failure"]["candidate_decision"]["stop_safe"] is False,
        "Failure replay no longer contains an unsafe candidate stop",
    )

    for relative, expected in data["sources"].items():
        source = REPO / relative
        check(source.is_file(), f"Missing replay source: {relative}")
        check(sha256(source) == expected, f"Replay source hash mismatch: {relative}")

    manifest = load_json(MANIFEST)
    canonical_results: dict[str, dict[str, Any]] = {}
    for name, record in manifest["canonical_artifacts"].items():
        target = REPO / record["path"]
        actual = sha256(target)
        match = actual == record["sha256"]
        canonical_results[name] = {
            "path": record["path"],
            "expected_sha256": record["sha256"],
            "actual_sha256": actual,
            "match": match,
        }
        check(match, f"Canonical artifact changed: {record['path']}")

    missing = [relative for relative in REQUIRED if not (PACKAGE / relative).is_file()]
    check(not missing, f"Missing required deliverables: {missing}")
    for relative in REQUIRED:
        check((PACKAGE / relative).stat().st_size > 0, f"Empty deliverable: {relative}")

    with zipfile.ZipFile(PACKAGE / "FINAL_DEFENSE_DECK.pptx") as archive:
        slides = [
            name
            for name in archive.namelist()
            if name.startswith("ppt/slides/slide") and name.endswith(".xml")
        ]
        notes = [
            name
            for name in archive.namelist()
            if name.startswith("ppt/notesSlides/notesSlide") and name.endswith(".xml")
        ]
    check(len(slides) == 15, f"Expected 15 slides, found {len(slides)}")
    check(len(notes) == 15, f"Expected 15 speaker-note pages, found {len(notes)}")

    qa_text = (PACKAGE / "JUDGE_QA.md").read_text(encoding="utf-8")
    question_count = sum(1 for line in qa_text.splitlines() if line.startswith("### "))
    check(question_count >= 25, f"Expected at least 25 judge questions, found {question_count}")

    receipt = {
        "schema": "gates-act-defense-package-verification-v1",
        "verified_at_utc": datetime.now(UTC).isoformat(),
        "status": "PASS",
        "demo_rebuild_sha256": after,
        "demo_cases": {
            "success": cases["success"]["run_id"],
            "failure": cases["failure"]["run_id"],
        },
        "headline": {
            "evaluation_groups": headline["evaluation_groups"],
            "effect_recall": pooled["effect_recall"],
            "effect_precision": pooled["effect_precision"],
            "nrmse": pooled["nrmse"],
            "stopping_authorized": stopping["authorized"],
            "actual_session_savings": stopping["actual_session_savings"],
        },
        "deck": {"slide_count": len(slides), "speaker_note_pages": len(notes)},
        "judge_questions": question_count,
        "canonical_artifacts": canonical_results,
        "required_deliverables": REQUIRED,
    }
    RECEIPT.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "PASS", "receipt": str(RECEIPT)}, indent=2))


if __name__ == "__main__":
    main()
