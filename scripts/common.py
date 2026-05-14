from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
LOGS = ROOT / "logs"
MEMORY = ROOT / "memory"
PLANS = ROOT / "plans"
EXPORTS = ROOT / "exports"
DASHBOARD = ROOT / "dashboard"


@dataclass
class LogEntry:
    path: Path
    day: date
    speaking: int = 0
    listening: int = 0
    reading: int = 0
    confidence: int = 0
    comprehension: int = 0
    text: str = ""


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8", newline="\n")


def extract_int(text: str, labels: list[str]) -> int:
    for label in labels:
        match = re.search(rf"^-?\s*{re.escape(label)}\s*:?\s*(\d+)", text, re.I | re.M)
        if match:
            return int(match.group(1))
    return 0


def load_logs() -> list[LogEntry]:
    entries: list[LogEntry] = []
    for path in sorted(LOGS.glob("20*.md")):
        try:
            day = datetime.strptime(path.stem, "%Y-%m-%d").date()
        except ValueError:
            continue
        text = read_text(path)
        entries.append(
            LogEntry(
                path=path,
                day=day,
                speaking=extract_int(text, ["Speaking minutes", "Speaking"]),
                listening=extract_int(text, ["Listening minutes", "Listening"]),
                reading=extract_int(text, ["Reading minutes", "Reading"]),
                confidence=extract_int(text, ["Confidence 1-5", "Confidence"]),
                comprehension=extract_int(text, ["Comprehension 1-5", "Comprehension"]),
                text=text,
            )
        )
    return entries


def current_streak(entries: list[LogEntry]) -> int:
    if not entries:
        return 0
    days = {entry.day for entry in entries}
    streak = 0
    cursor = date.today()
    if cursor not in days:
        cursor = max(days)
    while cursor in days:
        streak += 1
        cursor = date.fromordinal(cursor.toordinal() - 1)
    return streak


def cefr_estimate(entries: list[LogEntry]) -> str:
    speaking_hours = sum(e.speaking for e in entries) / 60
    listening_hours = sum(e.listening for e in entries) / 60
    avg_conf = average([e.confidence for e in entries if e.confidence])
    avg_comp = average([e.comprehension for e in entries if e.comprehension])
    score = speaking_hours * 0.8 + listening_hours * 0.5 + avg_conf * 3 + avg_comp * 2
    if score >= 95 and speaking_hours >= 35:
        return "B2-"
    if score >= 60 and speaking_hours >= 22:
        return "B1+"
    if score >= 35 and speaking_hours >= 12:
        return "B1"
    if score >= 18:
        return "A2+"
    return "A2"


def average(values: list[int]) -> float:
    return sum(values) / len(values) if values else 0.0


def difficulty_label(entries: list[LogEntry]) -> str:
    recent = entries[-5:]
    comp = average([e.comprehension for e in recent if e.comprehension])
    conf = average([e.confidence for e in recent if e.confidence])
    if comp >= 4.3 and conf >= 3.5:
        return "increase"
    if comp and comp < 3.0:
        return "simplify"
    return "hold"

