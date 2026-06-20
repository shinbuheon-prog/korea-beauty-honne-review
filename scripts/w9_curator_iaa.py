"""Calculate inter-annotator agreement for two curator label exports.

큐레이터 IAA(검증자 간 일치율 ≥80% 게이트). 자체구현(linear_weighted_kappa·signal_iou).

표준 대안(OSS·선택):
    - sklearn `cohen_kappa_score`(weights="linear")·Krippendorff α: 가중 kappa의 표준 레퍼런스 구현.
      자체 linear_weighted_kappa 검산용으로 병행 권장(`pip install scikit-learn krippendorff`).
    - Label Studio(Apache·셀프호스트): IAA 내장 라벨링 UI — N=50→N=200 라벨링 확장 시 채용 검토.
    참고: _handoff/product/2026-06-20_오픈소스_환경맥락_리서치.md
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from calibration import load_calibration_set, validate_calibration_set


@dataclass
class Label:
    review_id: str
    grade: int
    signals: set[str]
    eleven_items_filled_count: int
    needs_curator_review: bool | None


def console_path(path: Path) -> str:
    encoding = sys.stdout.encoding or "utf-8"
    return str(path).encode(encoding, errors="backslashreplace").decode(encoding)


def parse_count(value: Any) -> int:
    if isinstance(value, int):
        return value
    if isinstance(value, str):
        return int(value.split("/", 1)[0])
    raise ValueError(f"11항목 충실도 형식 오류: {value!r}")


def normalize_label(review_id: str, raw: dict[str, Any]) -> Label:
    grade = raw.get("grade")
    if not isinstance(grade, int) or grade not in range(1, 6):
        raise ValueError(f"{review_id}: grade 오류: {grade!r}")

    signals = raw.get("signals_applied", raw.get("signals", []))
    if not isinstance(signals, list) or not all(isinstance(signal, str) for signal in signals):
        raise ValueError(f"{review_id}: signals 오류")

    count = raw.get("eleven_items_filled_count", raw.get("eleven_items_filled"))
    if count is None and isinstance(raw.get("items"), list):
        count = len(raw["items"])
    count = parse_count(count)
    if not 0 <= count <= 11:
        raise ValueError(f"{review_id}: eleven_items_filled_count 오류: {count}")

    review_flag = raw.get("needs_curator_review")
    if review_flag is not None and not isinstance(review_flag, bool):
        raise ValueError(f"{review_id}: needs_curator_review 오류")

    return Label(review_id, grade, set(signals), count, review_flag)


def load_labels(path: Path) -> dict[str, Label]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    raw_labels = payload.get("raw_labels", payload.get("labels", payload))
    if isinstance(raw_labels, list):
        raw_labels = {item["review_id"]: item for item in raw_labels}
    if not isinstance(raw_labels, dict):
        raise ValueError(f"{path}: labels 또는 raw_labels 객체가 필요합니다")
    return {review_id: normalize_label(review_id, raw) for review_id, raw in raw_labels.items()}


def signal_iou(a: set[str], b: set[str]) -> float:
    union = a | b
    return len(a & b) / len(union) if union else 1.0


def linear_weighted_kappa(a: list[int], b: list[int]) -> float:
    if len(a) != len(b) or not a:
        raise ValueError("weighted kappa 계산에는 동일한 길이의 비어 있지 않은 라벨이 필요합니다")
    n = len(a)
    matrix = [[0] * 5 for _ in range(5)]
    for left, right in zip(a, b):
        matrix[left - 1][right - 1] += 1
    left_totals = [sum(row) for row in matrix]
    right_totals = [sum(matrix[i][j] for i in range(5)) for j in range(5)]
    observed = 0.0
    expected = 0.0
    for i in range(5):
        for j in range(5):
            weight = 1 - abs(i - j) / 4
            observed += weight * matrix[i][j] / n
            expected += weight * left_totals[i] * right_totals[j] / (n * n)
    return 1.0 if expected == 1 else (observed - expected) / (1 - expected)


def compare(left: dict[str, Label], right: dict[str, Label], expected_ids: list[str]) -> dict[str, Any]:
    missing_left = sorted(set(expected_ids) - left.keys())
    missing_right = sorted(set(expected_ids) - right.keys())
    extra_left = sorted(left.keys() - set(expected_ids))
    extra_right = sorted(right.keys() - set(expected_ids))
    if missing_left or missing_right or extra_left or extra_right:
        raise ValueError(
            "N15 라벨 ID 불일치: "
            f"left_missing={missing_left}, right_missing={missing_right}, "
            f"left_extra={extra_left}, right_extra={extra_right}"
        )

    details = []
    for review_id in expected_ids:
        a = left[review_id]
        b = right[review_id]
        details.append(
            {
                "review_id": review_id,
                "grade_a": a.grade,
                "grade_b": b.grade,
                "grade_exact": a.grade == b.grade,
                "signal_iou": signal_iou(a.signals, b.signals),
                "eleven_items_diff": abs(a.eleven_items_filled_count - b.eleven_items_filled_count),
            }
        )

    total = len(details)
    grade_rate = sum(item["grade_exact"] for item in details) / total
    kappa = linear_weighted_kappa(
        [left[review_id].grade for review_id in expected_ids],
        [right[review_id].grade for review_id in expected_ids],
    )
    signal_iou_avg = sum(item["signal_iou"] for item in details) / total
    items_within_one_rate = sum(item["eleven_items_diff"] <= 1 for item in details) / total
    return {
        "framework_version": "v1.3",
        "calibration_version": "N15-v1.3",
        "total": total,
        "summary": {
            "grade_simple_agreement_rate": grade_rate,
            "grade_linear_weighted_kappa": kappa,
            "signal_iou_avg": signal_iou_avg,
            "eleven_items_within_one_rate": items_within_one_rate,
            "phase1_curator_gate_pass": grade_rate >= 0.8 and kappa >= 0.7,
        },
        "case_details": details,
    }


def write_template(path: Path) -> None:
    cases = load_calibration_set()
    validate_calibration_set(cases)
    payload = {
        "framework_version": "v1.3",
        "calibration_version": "N15-v1.3",
        "labels": [
            {
                "review_id": case.review_id,
                "grade": None,
                "signals_applied": [],
                "eleven_items_filled_count": None,
                "needs_curator_review": None,
                "comment": "",
            }
            for case in cases
        ],
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote curator label template: {console_path(path)}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Calculate curator A vs B agreement for N15")
    parser.add_argument("curator_a", type=Path, nargs="?")
    parser.add_argument("curator_b", type=Path, nargs="?")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--write-template", type=Path)
    args = parser.parse_args()

    if args.write_template:
        write_template(args.write_template)
        return 0
    if not args.curator_a or not args.curator_b:
        parser.error("curator_a 와 curator_b JSON 파일이 필요합니다")

    cases = load_calibration_set()
    validate_calibration_set(cases)
    report = compare(load_labels(args.curator_a), load_labels(args.curator_b), [c.review_id for c in cases])
    serialized = json.dumps(report, ensure_ascii=False, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(serialized + "\n", encoding="utf-8")
        print(f"Wrote IAA report: {console_path(args.output)}")
    print(serialized)
    return 0 if report["summary"]["phase1_curator_gate_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
