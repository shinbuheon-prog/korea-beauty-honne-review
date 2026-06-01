"""Run cost-free repository checks before handoff or API execution."""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

from calibration import load_calibration_set, validate_calibration_set


WORKSPACE = Path(__file__).resolve().parent.parent
TEXT_SUFFIXES = {".html", ".json", ".md", ".py", ".ps1", ".sql", ".txt"}
SCRIPT_RE = re.compile(r"<script(?:\s[^>]*)?>(.*?)</script>", re.DOTALL | re.IGNORECASE)


def console_text(text: str) -> str:
    encoding = sys.stdout.encoding or "utf-8"
    return text.encode(encoding, errors="backslashreplace").decode(encoding)


def run(command: list[str], *, cwd: Path = WORKSPACE) -> None:
    print(console_text(f"+ {' '.join(command)}"))
    subprocess.run(command, cwd=cwd, check=True)


def validate_utf8_and_json() -> None:
    checked = 0
    for path in WORKSPACE.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        if any(part in {".git", "_results", "__pycache__"} for part in path.parts):
            continue
        text = path.read_text(encoding="utf-8")
        if path.suffix.lower() == ".json":
            json.loads(text)
        checked += 1
    print(f"UTF-8 + JSON OK: files={checked}")


def validate_python() -> None:
    for path in (WORKSPACE / "scripts").glob("*.py"):
        compile(path.read_text(encoding="utf-8"), str(path), "exec")
    print("Python compile OK")


def validate_inline_javascript() -> None:
    node = shutil.which("node")
    if not node:
        print("HTML inline JavaScript check skipped: node not installed")
        return
    checked = 0
    temp_root = WORKSPACE / "scripts" / "_results"
    temp_root.mkdir(parents=True, exist_ok=True)
    js_path = temp_root / ".preflight_inline.js"
    try:
        for html_path in (WORKSPACE / "demo").glob("*.html"):
            html = html_path.read_text(encoding="utf-8")
            for script in SCRIPT_RE.findall(html):
                js_path.write_text(script, encoding="utf-8")
                run([node, "--check", str(js_path)])
                checked += 1
    finally:
        js_path.unlink(missing_ok=True)
    print(f"HTML inline JavaScript OK: blocks={checked}")


def main() -> int:
    run([sys.executable, "scripts/build_curator_n15.py"])
    cases = load_calibration_set()
    validate_calibration_set(cases)
    print(f"Calibration merge OK: N={len(cases)}")
    validate_utf8_and_json()
    validate_python()
    validate_inline_javascript()
    run([sys.executable, "scripts/w2_ai_test.py", "--dry-run"])
    if shutil.which("git"):
        run(["git", "diff", "--check"])
    print("Preflight OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
