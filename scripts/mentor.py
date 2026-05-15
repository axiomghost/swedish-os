from __future__ import annotations

from datetime import datetime, date
import argparse
import subprocess
import sys
import textwrap
from pathlib import Path

from common import LOGS, MEMORY, ROOT, load_logs, read_text, write_text


SESSION_STEPS = [
    "check_in",
    "warmup",
    "listening",
    "challenge",
    "wrap",
]


def ask(prompt: str) -> str:
    print()
    return input(prompt.strip() + "\n> ").strip()


def say(text: str) -> None:
    print("\n" + textwrap.fill(text.strip(), width=88))


def append(path: Path, content: str) -> None:
    existing = read_text(path)
    write_text(path, existing.rstrip() + "\n\n" + content.strip() + "\n")


def today_log() -> Path:
    path = LOGS / f"{date.today().isoformat()}.md"
    if not path.exists():
        write_text(
            path,
            f"""# Swedish Log - {date.today().isoformat()}

- Speaking minutes: 0
- Listening minutes: 0
- Reading minutes: 0
- Confidence 1-5:
- Comprehension 1-5:
- CEFR feeling today: A2

## Mentor Session
""",
        )
    return path


def latest_previous_log() -> str:
    entries = [entry for entry in load_logs() if entry.day < date.today()]
    if not entries:
        return "No previous log yet. Today is baseline day."
    entry = entries[-1]
    return (
        f"Yesterday you logged {entry.speaking} min speaking, {entry.listening} min "
        f"listening, confidence {entry.confidence or '?'}/5, comprehension "
        f"{entry.comprehension or '?'}/5."
    )


def quick_feedback(swedish: str) -> list[str]:
    feedback: list[str] = []
    lower = swedish.lower()
    english_markers = [" i ", " the ", " and ", " because ", " but ", " with ", " for "]
    if any(marker in f" {lower} " for marker in english_markers):
        feedback.append("English leaked into the answer. Repair phrase: `Jag menar...` and restart the sentence in Swedish.")
    if lower.startswith(("igår jag", "idag jag", "förra", "nästa")):
        feedback.append("Word order watch: after a fronted time phrase, use verb second: `Igår gick jag...`, not `Igår jag gick...`.")
    if len(swedish.split()) < 8:
        feedback.append("Push for one longer sentence. Add a reason with `eftersom` or a contrast with `däremot`.")
    if "däremot" not in lower and "men" in lower:
        feedback.append("Upgrade one `men` sentence into `däremot` today.")
    if not feedback:
        feedback.append("Good: understandable output. Next rep: add one connector and one more detail.")
    return feedback


def update_metric_line(text: str, label: str, value: int) -> str:
    lines = text.splitlines()
    prefix = f"- {label}:"
    for i, line in enumerate(lines):
        if line.startswith(prefix):
            current = line.split(":", 1)[1].strip()
            try:
                value += int(current or "0")
            except ValueError:
                pass
            lines[i] = f"{prefix} {value}"
            return "\n".join(lines) + "\n"
    return text.rstrip() + f"\n- {label}: {value}\n"


def add_minutes(path: Path, label: str, minutes: int) -> None:
    write_text(path, update_metric_line(read_text(path), label, minutes))


def run_updates() -> None:
    for script in [
        "update_from_logs.py",
        "compact_memory.py",
        "recommend_content.py",
        "generate_daily_plan.py",
        "build_dashboard.py",
    ]:
        subprocess.run([sys.executable, str(ROOT / "scripts" / script)], check=True)


def recap() -> None:
    state = read_text(MEMORY / "current_state.md")
    active = read_text(MEMORY / "active_summary.md")
    cefr_line = next((line for line in state.splitlines() if line.startswith("- Overall:")), "- Overall: A2")
    focus_lines = [line for line in active.splitlines() if line.startswith("- ")][:3]
    focus = " ".join(focus_lines) if focus_lines else "Focus: practical speaking and listening."
    say(f"Välkommen tillbaka. {latest_previous_log()} Current estimate: {cefr_line.replace('- Overall:', '').strip()}. {focus}")


def check_in(path: Path) -> None:
    energy = ask("Check-in: svara kort på svenska. Hur mår du idag, och hur mycket energi har du?")
    append(path, f"### Check-in - {datetime.now().strftime('%H:%M')}\n\n{energy}")
    for item in quick_feedback(energy):
        print(f"- {item}")


def warmup(path: Path) -> None:
    say("Task 1: write 4-6 Swedish sentences about yesterday. Use at least one time phrase like `Igår`, `Efter jobbet`, or `På kvällen`.")
    answer = ask("Write your answer here. I will store it.")
    append(path, f"### Warmup: Yesterday\n\n{answer}")
    add_minutes(path, "Speaking minutes", 8)
    print("\nFeedback:")
    for item in quick_feedback(answer):
        print(f"- {item}")


def listening(path: Path) -> None:
    content = read_text(ROOT / "exports" / "content_today.md")
    recommendation = next((line for line in content.splitlines() if line.startswith("- [")), "- [SVT Nyheter](https://www.svt.se/nyheter) - one short clip or article")
    say("Task 2: listen or watch this one item. Do not browse. Use this link, then come back and report.")
    print()
    print(recommendation)
    minutes_raw = ask("After watching/listening, how many minutes did you spend?")
    try:
        minutes = int(minutes_raw)
    except ValueError:
        minutes = 10
    summary = ask("Now summarize it in Swedish in 3-5 sentences. No English unless truly necessary.")
    append(path, f"### Listening Summary\n\nMinutes: {minutes}\n\n{summary}")
    add_minutes(path, "Listening minutes", minutes)
    print("\nChallenge questions:")
    print("- Vad var huvudpoängen?")
    print("- Vilket ord eller uttryck vill du kunna använda själv?")
    print("- Håller du med? Svara med `Jag håller med eftersom...` or `Däremot tycker jag...`.")
    response = ask("Answer those questions in Swedish.")
    append(path, f"### Listening Challenge\n\n{response}")
    for item in quick_feedback(response):
        print(f"- {item}")


def reading_or_practical_challenge(path: Path) -> None:
    say("Task 3: practical Swedish. Choose one: describe a real errand you need to do in Sweden, or read one short 8 Sidor/SVT article and explain it like a colleague asked you.")
    minutes_raw = ask("How many reading/prep minutes did this take?")
    try:
        minutes = int(minutes_raw)
    except ValueError:
        minutes = 5
    answer = ask("Write your Swedish explanation.")
    append(path, f"### Practical Challenge\n\nReading/prep minutes: {minutes}\n\n{answer}")
    add_minutes(path, "Reading minutes", minutes)
    for item in quick_feedback(answer):
        print(f"- {item}")


def wrap(path: Path) -> None:
    confidence = ask("Confidence 1-5?")
    comprehension = ask("Comprehension 1-5?")
    stuck = ask("One thing you tried to say but could not?")
    append(
        path,
        f"""### Wrap-up

- Confidence 1-5: {confidence}
- Comprehension 1-5: {comprehension}
- Stuck phrase: {stuck}
""",
    )
    text = read_text(path)
    lines = []
    for line in text.splitlines():
        if line.startswith("- Confidence 1-5:"):
            line = f"- Confidence 1-5: {confidence}"
        if line.startswith("- Comprehension 1-5:"):
            line = f"- Comprehension 1-5: {comprehension}"
        lines.append(line)
    write_text(path, "\n".join(lines) + "\n")
    run_updates()
    say("Done. I updated the log, memory, recommendations, tomorrow's plan, and dashboard. Bra jobbat. Come back with: Mentor, I'm here.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the Swedish OS mentor session.")
    parser.add_argument("--check", action="store_true", help="Verify mentor startup without writing a session log.")
    args = parser.parse_args()
    if args.check:
        run_updates()
        print("Mentor ready.")
        print(latest_previous_log())
        print(read_text(ROOT / "exports" / "content_today.md").splitlines()[0])
        return

    path = today_log()
    run_updates()
    recap()
    check_in(path)
    warmup(path)
    listening(path)
    reading_or_practical_challenge(path)
    wrap(path)


if __name__ == "__main__":
    main()
