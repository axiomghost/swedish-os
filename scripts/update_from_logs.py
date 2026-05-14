from __future__ import annotations

from collections import Counter
from datetime import date
import re

from common import MEMORY, average, cefr_estimate, current_streak, difficulty_label, load_logs, write_text


WEAKNESS_PATTERNS = {
    "word order": ["word order", "verb second", "v2", "ordfoljd", "ordfoljd"],
    "past tense": ["past tense", "preteritum", "supinum", "har gjort", "gjorde"],
    "listening speed": ["fast", "snabbt", "native speed", "missed", "did not understand"],
    "hesitation": ["stuck", "hesitat", "fastnade", "could not say", "kunde inte"],
    "prepositions": ["preposition", "pa", "i", "till", "for"],
    "pronunciation": ["pronunciation", "uttal", "accent"],
}


def count_weaknesses(log_text: str) -> Counter:
    lowered = log_text.lower()
    counts = Counter()
    for weakness, needles in WEAKNESS_PATTERNS.items():
        if any(needle in lowered for needle in needles):
            counts[weakness] += 1
    return counts


def extract_new_words(log_text: str) -> list[str]:
    section = re.search(r"## New Words Or Phrases\s*(.+?)(?:\n## |\Z)", log_text, re.I | re.S)
    if not section:
        return []
    words = []
    for line in section.group(1).splitlines():
        cleaned = line.strip(" -\t")
        if cleaned:
            words.append(cleaned)
    return words[:12]


def main() -> None:
    entries = load_logs()
    weakness_counts = Counter()
    new_words: list[str] = []
    for entry in entries:
        weakness_counts.update(count_weaknesses(entry.text))
        new_words.extend(extract_new_words(entry.text))

    speaking_hours = sum(e.speaking for e in entries) / 60
    listening_hours = sum(e.listening for e in entries) / 60
    confidence = average([e.confidence for e in entries if e.confidence])
    comprehension = average([e.comprehension for e in entries if e.comprehension])
    cefr = cefr_estimate(entries)
    difficulty = difficulty_label(entries)

    state = f"""# Current State

Date: {date.today().isoformat()}

## CEFR Estimate

- Overall: {cefr}
- Reading: A2+
- Listening: {"B1-" if listening_hours >= 10 else "A2"}
- Speaking: {"B1-" if speaking_hours >= 12 else "A2-"}
- Workplace readiness: {"building B1 reliability" if cefr != "A2" else "early A2, not yet reliable under pressure"}

## Progress Metrics

- Logged days: {len(entries)}
- Current streak: {current_streak(entries)}
- Speaking hours: {speaking_hours:.1f}
- Listening hours: {listening_hours:.1f}
- Average confidence: {confidence:.1f}/5
- Average comprehension: {comprehension:.1f}/5
- Difficulty adjustment: {difficulty}

## Operating Target

Aim for 75-85% comprehension. If content feels effortless, increase speed, topic complexity, or remove subtitles. If it feels chaotic, use transcript/subtitles first, then repeat without them.

## Current Focus

1. Short spontaneous answers without switching to English.
2. Listening to native-speed Swedish in small, repeatable chunks.
3. High-frequency workplace phrases.
4. Confidence under mild pressure.
5. Topic vocabulary around daily life, tech, mobility, climbing, and plans.
"""
    write_text(MEMORY / "current_state.md", state)

    active = weakness_counts.most_common()
    if not active:
        active = [
            ("spontaneous speech stalls", 1),
            ("verb-second word order", 1),
            ("listening speed", 1),
        ]
    weakness_lines = [
        "| Weakness | Evidence | Priority | Next Drill |",
        "|---|---|---:|---|",
    ]
    drills = {
        "word order": "Retell yesterday starting with a time phrase: Igar..., Efter jobbet...",
        "past tense": "Describe 5 things you did, then 5 things you have done.",
        "listening speed": "Repeat one native clip 3 times: gist, details, shadowing.",
        "hesitation": "Answer 60-second prompts and use repair phrases instead of English.",
        "prepositions": "Collect 10 verb+preposition phrases from today's input.",
        "pronunciation": "Shadow 30 seconds and record yourself once.",
        "spontaneous speech stalls": "60-second answers with no script.",
        "verb-second word order": "Retell yesterday using time phrase first.",
    }
    for name, count in active[:8]:
        priority = "High" if count >= 2 or name in {"hesitation", "listening speed"} else "Medium"
        weakness_lines.append(f"| {name} | Seen {count} time(s) in logs or baseline | {priority} | {drills.get(name, 'Use in 5 spoken sentences tomorrow.')} |")

    write_text(
        MEMORY / "weaknesses.md",
        "# Weaknesses\n\nThis file is updated from logs. Keep it blunt and useful.\n\n## Active Weaknesses\n\n"
        + "\n".join(weakness_lines)
        + "\n\n## Watchlist\n\n- Pronunciation confidence\n- Long noun phrases\n- Prepositions after common verbs\n- Avoiding English fallback\n",
    )

    if new_words:
        vocab_path = MEMORY / "vocabulary.md"
        existing = vocab_path.read_text(encoding="utf-8") if vocab_path.exists() else "# Vocabulary\n"
        additions = "\n".join(f"- {word}" for word in dict.fromkeys(new_words))
        if additions not in existing:
            write_text(vocab_path, existing.rstrip() + "\n\n## New Words From Logs\n\n" + additions + "\n")


if __name__ == "__main__":
    main()

