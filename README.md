# Swedish Learning OS

A lightweight local system for moving from A2 Swedish toward conversational/workplace B2 with minimal planning overhead.

## Daily Use

The main interface is now the mentor. Use one of these:

```powershell
C:\Users\umarf\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe scripts/mentor.py
```

or double-click:

```text
Start-Mentor.cmd
```

The mentor asks one thing at a time, records your answers, gives quick feedback, assigns content, challenges your understanding, and updates the system.

## Manual Fallback

1. Open `plans/today.md`.
2. Follow the morning, day, and evening instructions.
3. Create a short log in `logs/YYYY-MM-DD.md`.
4. Run:

```powershell
python scripts/run_daily.py
```

5. Open `dashboard/index.html` to see progress.

## What The System Tracks

- Speaking hours
- Listening hours
- Streak
- Estimated CEFR
- Confidence trend
- Vocabulary growth
- Recurring weaknesses

## Weekly Review

Once a week, read:

- `memory/current_state.md`
- `memory/weaknesses.md`
- `exports/content_today.md`

Then keep following the generated daily plans. Do not redesign the system unless it is adding friction.

## Voice Practice

Use the prompt in `prompts/speaking_prompts.md` with a voice conversation tool or tutor. The goal is not perfect Swedish; the goal is staying in Swedish under pressure.
