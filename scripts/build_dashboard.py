from __future__ import annotations

from datetime import date
import html
import re

from common import DASHBOARD, MEMORY, average, cefr_estimate, current_streak, load_logs, read_text, write_text


def weakness_items() -> list[str]:
    text = read_text(MEMORY / "weaknesses.md")
    items = []
    for line in text.splitlines():
        if line.startswith("| ") and "Weakness" not in line and "---" not in line:
            parts = [part.strip() for part in line.strip("|").split("|")]
            if parts:
                items.append(parts[0])
    return items[:6]


def metric(label: str, value: str) -> str:
    return f'<section class="metric"><span>{html.escape(label)}</span><strong>{html.escape(value)}</strong></section>'


def main() -> None:
    entries = load_logs()
    speaking = sum(e.speaking for e in entries) / 60
    listening = sum(e.listening for e in entries) / 60
    confidence = average([e.confidence for e in entries if e.confidence])
    comprehension = average([e.comprehension for e in entries if e.comprehension])
    vocab = read_text(MEMORY / "vocabulary.md")
    vocab_count = len(re.findall(r"^- ", vocab, re.M))
    weaknesses = weakness_items()
    recent = entries[-14:]
    bars = "\n".join(
        f'<div class="bar" title="{entry.day}: confidence {entry.confidence}, comprehension {entry.comprehension}"><span style="height:{max(entry.confidence,1)*18}%"></span><em style="height:{max(entry.comprehension,1)*18}%"></em></div>'
        for entry in recent
    )
    weakness_html = "\n".join(f"<li>{html.escape(item)}</li>" for item in weaknesses) or "<li>No logs yet. Baseline weaknesses apply.</li>"

    page = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Swedish OS Dashboard</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <main>
    <header>
      <p>Swedish Learning OS</p>
      <h1>Today: speak first, then listen hard.</h1>
      <a href="../plans/today.md">Open today's plan</a>
    </header>

    <div class="grid">
      {metric("Streak", str(current_streak(entries)))}
      {metric("Speaking hours", f"{speaking:.1f}")}
      {metric("Listening hours", f"{listening:.1f}")}
      {metric("Estimated CEFR", cefr_estimate(entries))}
      {metric("Confidence avg", f"{confidence:.1f}/5")}
      {metric("Vocabulary items", str(vocab_count))}
    </div>

    <section class="panel">
      <h2>Confidence and comprehension</h2>
      <div class="legend"><span>Confidence</span><em>Comprehension</em></div>
      <div class="bars">{bars or '<p>No daily logs yet.</p>'}</div>
    </section>

    <section class="panel">
      <h2>Recurring weaknesses</h2>
      <ul>{weakness_html}</ul>
    </section>

    <footer>Last built: {date.today().isoformat()}</footer>
  </main>
</body>
</html>
"""
    write_text(DASHBOARD / "index.html", page)


if __name__ == "__main__":
    main()

