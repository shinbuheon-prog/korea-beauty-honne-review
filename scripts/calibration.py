"""Shared loader and validator for the framework v1.4 calibration set."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any


WORKSPACE = Path(__file__).resolve().parent.parent
PROMPTS_DIR = WORKSPACE / "prompts"
CAL_BASE_PATH = PROMPTS_DIR / "calibration_set_n10.json"
CAL_PATCH_PATH = PROMPTS_DIR / "calibration_v1_3_patch.json"
CAL_ADDITIONS_PATH = PROMPTS_DIR / "calibration_v1_2_additions.json"


@dataclass
class CalibrationCase:
    review_id: str
    review_text: str
    language: str
    metadata: dict[str, Any]
    context: dict[str, Any]
    ground_truth: dict[str, Any]


def load_calibration_set() -> list[CalibrationCase]:
    """Merge the N10 base, v1.3 patch, and N5 additions into the formal N15 set."""
    base = json.loads(CAL_BASE_PATH.read_text(encoding="utf-8"))
    patch = json.loads(CAL_PATCH_PATH.read_text(encoding="utf-8"))
    additions = json.loads(CAL_ADDITIONS_PATH.read_text(encoding="utf-8"))
    patches_by_id = {item["review_id"]: item for item in patch["patches"]}

    raw_items = []
    for item in base["items"]:
        review_id = item["review_id"]
        if review_id not in patches_by_id:
            raise ValueError(f"v1.3 patch 누락: {review_id}")
        merged = dict(item)
        merged["ground_truth"] = {**item["ground_truth"], **patches_by_id[review_id]}
        raw_items.append(merged)
    raw_items.extend(additions["items"])

    return [
        CalibrationCase(
            review_id=item["review_id"],
            review_text=item["review_text"],
            language=item["language"],
            metadata=item["metadata"],
            context=item["context"],
            ground_truth=item["ground_truth"],
        )
        for item in raw_items
    ]


def validate_calibration_set(cases: list[CalibrationCase]) -> None:
    """Validate the minimum invariants required by the offline and API runners."""
    if len(cases) != 15:
        raise ValueError(f"calibration case 수 오류: expected=15 actual={len(cases)}")

    ids = [case.review_id for case in cases]
    if len(ids) != len(set(ids)):
        raise ValueError("calibration review_id 중복")

    for case in cases:
        gt = case.ground_truth
        count = gt.get("eleven_items_filled_count")
        if not isinstance(count, int) or not 0 <= count <= 11:
            raise ValueError(f"{case.review_id}: eleven_items_filled_count 오류: {count}")
        wait_env = gt.get("wait_environment_truth")
        if not isinstance(wait_env, dict) or wait_env.get("level") not in {
            "L1",
            "L2",
            "L3",
            "unknown",
        }:
            raise ValueError(f"{case.review_id}: wait_environment_truth 오류")
        hashigo = gt.get("hashigo_context_truth")
        if not isinstance(hashigo, dict) or not isinstance(hashigo.get("has_hashigo"), bool):
            raise ValueError(f"{case.review_id}: hashigo_context_truth 오류")


def as_export_payload(cases: list[CalibrationCase]) -> dict[str, Any]:
    validate_calibration_set(cases)
    return {
        "version": "v1.3-merged-n15",
        "framework_version": "v1.3",
        "source_files": [
            CAL_BASE_PATH.name,
            CAL_PATCH_PATH.name,
            CAL_ADDITIONS_PATH.name,
        ],
        "item_count": len(cases),
        "items": [asdict(case) for case in cases],
    }

