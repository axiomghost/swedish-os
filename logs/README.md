# Logs

Create one log per day named `YYYY-MM-DD.md`.

Fast template:

```markdown
# Swedish Log - YYYY-MM-DD

- Speaking minutes:
- Listening minutes:
- Reading minutes:
- Confidence 1-5:
- Comprehension 1-5:
- CEFR feeling today: A2 / A2+ / B1-

## Three Sentences In Swedish

1.
2.
3.

## What I Tried To Say But Could Not

-

## Mistakes Or Hesitations I Noticed

-

## New Words Or Phrases

-

## Content Consumed

-

## One Thing That Felt Easier

-
```

After logging, run:

```powershell
python scripts/update_from_logs.py
python scripts/generate_daily_plan.py
python scripts/build_dashboard.py
```

