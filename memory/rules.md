# Swedish OS Rules

## Philosophy

- Speaking and listening come first.
- Use real Swedish from real contexts.
- Prefer daily repetition over heroic study days.
- Grammar is repaired through output, not isolated drills.
- Confidence matters because conversation requires speed.

## Difficulty Rule

Target 75-85% comprehension.

- Above 90%: make it harder tomorrow.
- 75-85%: stay near this level.
- Below 70%: simplify tomorrow, add transcript/subtitles, repeat more.

## Daily Minimum

If time is short, do only this:

1. Speak Swedish for 10 minutes.
2. Listen to Swedish for 10 minutes.
3. Write a 5-line log in `logs/YYYY-MM-DD.md`.

## No-Planning Rule

The learner should not decide what to study. Run the scripts, open `plans/today.md`, follow the instructions, and log what happened.

## Mentor-Orchestrator Rule

Default interaction should happen through one mentor interface.

- In chat, the learner says: `Mentor, I'm here.`
- Locally, the learner runs: `python scripts/mentor.py`
- The mentor gives one task at a time.
- The mentor records answers in the correct markdown files.
- The mentor updates weaknesses, vocabulary, state, recommendations, plan, and dashboard.
- Manual file editing is a fallback, not the normal workflow.

## Comprehension Adaptation Rule

The learner is around A2+ approaching B1 in writing and has B1 grammar awareness, but often misses the meaning of mentor-written Swedish sentences.

- Use short Swedish sentences.
- Use one idea per sentence.
- Prefer high-frequency words.
- Give key phrase glosses in English when needed.
- Check comprehension before moving on.
- Ask the learner to paraphrase instructions in simple Swedish.
- Avoid long paragraphs in Swedish.

## Grammar Memory Rule

Important grammar should be saved in `memory/grammar.md`.

- Save grammar only when it appears in real practice or Rivstart work.
- Keep rules short.
- Add examples.
- Track what the learner understands.
- Track what needs repetition.

## Memory Hygiene Rule

Prevent drift by separating raw history from active coaching memory.

- `logs/` stores raw session history.
- `memory/active_summary.md` is the first file the mentor should use for current priorities.
- `memory/weaknesses.md` stores recurring patterns only.
- `memory/vocabulary.md` stores reusable chunks only.
- Old one-off mistakes should not drive future lessons.
- If a task does not improve speaking, listening, confidence, or real-world Swedish, it should not enter the core workflow.

## Log Rule

Every evening log should include:

- Minutes spoken
- Minutes listened
- Confidence from 1-5
- Comprehension from 1-5
- Three Swedish sentences
- Stuck words or phrases
- One thing that felt easier
