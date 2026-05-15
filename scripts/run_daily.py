from __future__ import annotations

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = [
    "update_from_logs.py",
    "compact_memory.py",
    "recommend_content.py",
    "generate_daily_plan.py",
    "build_dashboard.py",
]


def main() -> None:
    for script in SCRIPTS:
        subprocess.run([sys.executable, str(ROOT / "scripts" / script)], check=True)
    print("Swedish OS updated.")
    print(f"Plan: {ROOT / 'plans' / 'today.md'}")
    print(f"Dashboard: {ROOT / 'dashboard' / 'index.html'}")


if __name__ == "__main__":
    main()
