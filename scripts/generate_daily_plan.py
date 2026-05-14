from __future__ import annotations

from datetime import date

from common import PLANS, cefr_estimate, difficulty_label, load_logs, write_text


def main() -> None:
    entries = load_logs()
    cefr = cefr_estimate(entries)
    difficulty = difficulty_label(entries)
    if difficulty == "simplify":
        listening = "Radio Sweden pa latt svenska or 8 Sidor with transcript"
        challenge = "Use subtitles/transcript, then repeat once without reading."
        speaking_minutes = 20
    elif difficulty == "increase":
        listening = "SVT Nyheter, Teknikveckan, SweClockers, or native YouTube"
        challenge = "First pass without subtitles. Second pass for repair."
        speaking_minutes = 35
    else:
        listening = "SVT Nyheter, SVT Play short clip, or Svenska med Kalle"
        challenge = "Subtitles first pass, no subtitles second pass."
        speaking_minutes = 25

    content = f"""# Daily Plan - {date.today().isoformat()}

Estimated level: {cefr}  
Target difficulty: 75-85% comprehension  
Difficulty mode: {difficulty}

## Morning - 15 Minutes

1. Read aloud:
   - Jag skulle saga att...
   - Det beror pa...
   - Det jag menar ar...
   - Om jag forstar dig ratt...
2. Speak for 60 seconds each:
   - Vad gjorde du igar?
   - Vad jobbar du med just nu?
   - Vad vill du bli battre pa i svenska?
3. Connector of the day: `däremot`.

## Day - Passive Immersion

Do 25-40 minutes:

- Source: {listening}
- Method: {challenge}
- Write 5 useful phrases in `memory/vocabulary.md`.

## Evening - Speaking Practice

Do {speaking_minutes}-35 minutes.

1. Warm-up: describe your day in Swedish for 3 minutes.
2. Main topic: explain one technical or hobby topic simply.
3. Real-world topic: talk about transport, errands, food, work, or weekend plans near Malmo/Lund.
4. Repair rule: stay in Swedish with `Jag fastnade lite dar. Jag menar...`
5. Final challenge: summarize today's content in 5 Swedish sentences.

## After Session

Create `logs/{date.today().isoformat()}.md`, then run:

```powershell
python scripts/update_from_logs.py
python scripts/recommend_content.py
python scripts/generate_daily_plan.py
python scripts/build_dashboard.py
```

## Done Means

- Speaking logged
- Listening logged
- Confidence and comprehension scored
- At least one weakness noticed
"""
    write_text(PLANS / "today.md", content)


if __name__ == "__main__":
    main()

