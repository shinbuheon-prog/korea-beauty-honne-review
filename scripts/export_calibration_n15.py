"""Export the formal merged N15 calibration artifact."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from calibration import as_export_payload, load_calibration_set


DEFAULT_OUTPUT = Path(__file__).resolve().parent / "_results" / "calibration_n15_v1_3.json"


def console_path(path: Path) -> str:
    encoding = sys.stdout.encoding or "utf-8"
    return str(path).encode(encoding, errors="backslashreplace").decode(encoding)


def main() -> int:
    parser = argparse.ArgumentParser(description="Export the merged v1.3 N15 calibration set")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    payload = as_export_payload(load_calibration_set())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Exported calibration N={payload['item_count']}: {console_path(args.output)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
