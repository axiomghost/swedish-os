from __future__ import annotations

from collections import Counter
from datetime import date
import re

from common import MEMORY, load_logs, write_text


PATTERNS = {
    "verb-second word order after time phrases": [
        r"\bigår jag\b",
        r"\bidag jag\b",
        r"\bsenare vi\b",
        r"\befter det,?\s+jag\b",
        r"\bklockan \w+,?\s+jag\b",
    ],
    "past tense for daily routines": [
        r"\bjag duscha\b",
        r"\bjag äta\b",
        r"\bjag åka\b",
        r"\bjag arbetet\b",
        r"\bskrivde\b",
        r"\bträffa\b",
    ],
    "workplace and job-search chunks": [
        r"\btill jobba\b",
        r"\bpå jobbat\b",
        r"\bkolleag",
        r"\bskicka anmäla\b",
        r"\bnya jobb\b",
    ],
    "technical English fallback": [
        r"\bartifical\b",
        r"\bcomplex\b",
        r"\bwithout\b",
        r"\bautomatically\b",
        r"\btough\b",
        r"\bagent building\b",
    ],
    "kan + infinitive": [
        r"\bkan bygger\b",
        r"\bkan läser\b",
        r"\bkan svarar\b",
    ],
    "Swedish language and free-time phrases": [
        r"\blära mig svensk\b",
        r"\bi mitt fritid\b",
    ],
    "nature and safety reading comprehension": [
        r"\bförsiktig\b",
        r"\bförsktig\b",
        r"\bförstiga\b",
        r"\bnaturen\b",
    ],
    "motivation and efficient learning chunks": [
        r"\botålig\b",
        r"\beffek",
        r"\bkortare tid\b",
    ],
}


DRILLS = {
    "verb-second word order after time phrases": "Use 5 time-first sentences: `Igår vaknade jag`, `Senare åt vi`, `Efter det åkte jag`.",
    "past tense for daily routines": "Retell yesterday using only past tense: `vaknade`, `duschade`, `åt`, `åkte`, `träffade`.",
    "workplace and job-search chunks": "Practice: `på jobbet`, `till jobbet`, `mina kollegor`, `skicka ansökningar`, `söka jobb`.",
    "technical English fallback": "Explain one technical idea using Swedish chunks: `ett program som kan`, `utan min hjälp`, `automatiskt`.",
    "kan + infinitive": "Make 6 sentences with `kan + infinitive`: `kan bygga`, `kan läsa`, `kan svara`.",
    "Swedish language and free-time phrases": "Repeat: `Jag lär mig svenska på min fritid` in 3 variations.",
    "nature and safety reading comprehension": "Review: `försiktig`, `Var försiktig i naturen`, `djur kan bli arga`, `komma för nära`.",
    "motivation and efficient learning chunks": "Practice: `Jag har lite tid`, `Jag måste lära mig effektivt`, `på kortare tid`, `jag blir otålig`.",
}


def count_patterns(text: str) -> Counter[str]:
    lowered = text.lower()
    counts: Counter[str] = Counter()
    for pattern_name, regexes in PATTERNS.items():
        for regex in regexes:
            counts[pattern_name] += len(re.findall(regex, lowered))
    return counts


def latest_signal(entries) -> str:
    if not entries:
        return "No learning logs yet. Start with baseline A2 speaking and listening tasks."
    latest = entries[-1]
    confidence = latest.confidence or "?"
    comprehension = latest.comprehension or "?"
    return (
        f"Latest log: {latest.day.isoformat()} with {latest.speaking} speaking minutes, "
        f"{latest.listening} listening minutes, {latest.reading} reading minutes, "
        f"confidence {confidence}/5, comprehension {comprehension}/5."
    )


def main() -> None:
    entries = load_logs()
    recent = entries[-7:]
    recent_counts: Counter[str] = Counter()
    for entry in recent:
        recent_counts.update(count_patterns(entry.text))

    priorities = [item for item, count in recent_counts.most_common(6) if count > 0]
    if not priorities:
        priorities = [
            "verb-second word order after time phrases",
            "past tense for daily routines",
            "technical English fallback",
        ]

    speaking_hours = sum(entry.speaking for entry in entries) / 60
    listening_hours = sum(entry.listening for entry in entries) / 60
    reading_hours = sum(entry.reading for entry in entries) / 60

    lines = [
        "# Active Mentor Summary",
        "",
        f"Updated: {date.today().isoformat()}",
        "",
        "This compact memory is the Mentor's first context. Raw logs stay detailed; this file keeps coaching focused.",
        "",
        "## Current North Star",
        "",
        "- Build strong conversational/workplace Swedish.",
        "- Prioritize speaking, listening, practical output, and confidence.",
        "- Keep tasks concrete, challenging, and low-friction.",
        "",
        "## Current Level Estimate",
        "",
        "- Overall: A2",
        "- Output: A2 with A2+ communicative intent",
        "- Listening: A2- to A2 until tested more",
        "- Workplace Swedish: early A2, improving through chunks",
        "",
        "## Recent Signal",
        "",
        f"- {latest_signal(entries)}",
        f"- Total speaking hours: {speaking_hours:.1f}",
        f"- Total listening hours: {listening_hours:.1f}",
        f"- Total reading hours: {reading_hours:.1f}",
        "- Learner found recall difficult but strongly endorsed repeated exposure and practical challenge as the right learning style.",
        "",
        "## Active Priorities",
        "",
    ]
    for priority in priorities:
        lines.append(f"- {priority}: {DRILLS[priority]}")

    lines.extend(
        [
            "",
            "## Do Not Drift",
            "",
            "- Do not turn sessions into grammar lectures.",
            "- Do not assign passive content without a follow-up challenge.",
            "- Do not assign vague input sources. Use a specific item, or ask for exact title/link before judging comprehension.",
            "- Do not pretend to judge comprehension of unseen audio/video. If the item is inaccessible, test Swedish output honestly and ask for more source detail.",
            "- Do not store every typo as a permanent weakness.",
            "- Do not make the learner organize files manually.",
            "- Always give one task, wait, correct, record, then continue.",
            "- Learner dislikes school-style/easy-reader study; prefer practical, challenging, mentor-like tasks with immediate use.",
            "- End sessions decisively after warm-up, challenge, input, comprehension check, and wrap-up. Do not let chat continue indefinitely.",
            "",
            "## Memory Hygiene Rule",
            "",
            "- Logs are raw history.",
            "- This file is active memory.",
            "- `memory/weaknesses.md` should contain recurring patterns, not every mistake.",
            "- `memory/vocabulary.md` should contain reusable chunks, not isolated clutter.",
        ]
    )
    write_text(MEMORY / "active_summary.md", "\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
