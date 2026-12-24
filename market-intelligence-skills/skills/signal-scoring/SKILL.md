---
name: signal-scoring
description: Scores every market finding on a consistent rubric - impact, urgency, relevance to the subject, evidence strength and novelty - and returns a ranked signal log (JSON and CSV) that later runs can diff against. Use whenever findings must be prioritised, compared across regions or tracked over time, or before writing a market report or digest.
---

# Signal scoring

Each finding becomes one signal row. The rubric is in `references/scoring-rubric.md`.

## Signal schema

```json
{
  "id": "short-stable-slug",
  "region": "ANZ",
  "category": "regulation | government | analyst | market-news | competitor | vertical-demand | voice-of-market | pricing | subject-news",
  "headline": "One line, plain words",
  "detail": "Two to three sentences: what happened and when",
  "date": "YYYY-MM-DD",
  "status": "in-force | commencing | proposed | event | trend",
  "verticals": ["legal", "accounting"],
  "implication": "The business problem it creates, as a hypothesis",
  "direction": "tailwind | headwind | neutral",
  "scores": {"impact": 1, "urgency": 1, "relevance": 1, "evidence": 1, "novelty": 1},
  "priority": 0.0,
  "sources": [{"title": "", "url": "", "tier": "T1"}]
}
```

`priority = 0.30*impact + 0.25*urgency + 0.25*relevance + 0.20*evidence` (each 1 to 5),
then `x 1.2` if `novelty >= 4`. Round to one decimal. The scale runs to 6.0; treat 4.0 and above as urgent.

## Rules

- `id` must be stable across runs for the same story (use the instrument or event name), so digests can find what is new.
- A signal with only T4 sources caps `evidence` at 2.
- Headwinds are scored the same way as tailwinds and are never dropped.
- Keep `[TO VERIFY]` in `detail` when any number is unconfirmed.

## Output

`signals.json` (list of rows) and `signals.csv`, sorted by priority. In digest mode,
add `"change": "new | updated | unchanged"` by comparing ids with the previous run.
