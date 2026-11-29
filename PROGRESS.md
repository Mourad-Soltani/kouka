# Kouka Progress Log

## Current status
- **Date**: 2026-11-29
- **Sprint**: 0
- **Week / Day**: Week 1, Day 3 (schema + metric stubs + validation template)
- **Gate status**: Week 1 gate not yet met (smoke test end-to-end still placeholder). Do not advance to Week 2 until Day 4–5 smoke path is working.

## This run (2026-11-29)
- Cloned existing private repo (initial scaffold already present: ENGINEERING_HANDOFF.md, minimal runner, base adapter, pyproject, .gitignore, Makefile).
- Created `evalset/schema.json` (JSON Schema for eval items; fields inferred from Week 2 acceptance criteria in ENGINEERING_HANDOFF.md because full Week 2 Guide is referenced but not embedded).
- Created metric stub modules under `harness/metrics/` with docstrings describing citation precision/recall, abstention TPR, faithfulness, FactScore, cost, and latency (exact verbatim match to future METHODOLOGY.md still pending).
- Created `evalset/VALIDATION.md` template with agreement table and rejection log placeholders matching Week 2 quality gates.
- Ambiguity flagged: exact schema field list and metric formula text live in companion "Week 2 Guide" / METHODOLOGY.md which are not yet in-repo. Schema is a minimal valid starting point; will be refined if/when the guide is added.

## Next steps (next run)
1. Day 4–5: Implement `harness/adapters/openai_gpt5.py` (schema-valid ModelResponse).
2. Author 3 placeholder items in `evalset/public_dev.jsonl` (1 easy, 1 medium, 1 hard).
3. Extend minimal `harness/runner.py` so `python -m harness.runner --evalset=public_dev --models=gpt5 --condition=c1` loads items, calls adapter, and writes real `baselines/results/gpt5/scores.json`.
4. Confirm Week 1 gate: one question flows end-to-end.
5. Then update PROGRESS.md and only then consider Week 2.

## Blockers / risks
- None blocking Day 3.
- Risk (from handoff): do not build full runner or all adapters before smoke test.
- Private paths remain gitignored (no private_gold, calibration, prompts, config.yaml, corpus committed).

## Open issues
- Exact metric definitions and full schema still need alignment with METHODOLOGY.md / Week 2 Guide once available.
