# Kouka Progress Log

## Current status
- **Date**: 2026-11-30 (morning run)
- **Sprint**: 0
- **Week / Day**: Week 1 Day 3 (schema, interfaces, smoke test)
- **Gate status**: Smoke path executable via real adapter interface (stub). Schema validates. ADRs for D1/D3/D4 recorded (defaults). Week 1 gate still open: corpus-frozen tag + expert contracts remain founder-owned.

## This run (2026-11-30)
- Implemented harness/adapters/openai_adapter.py (stub by default for offline smoke; real OpenAI path when key present).
- Created evalset/placeholder.jsonl with 3 placeholder items (flagged placeholder:true, excluded from real splits).
- Updated harness/runner.py so `python -m harness.runner --evalset=placeholder --models=m1 --condition=c2` calls the adapter and writes baselines/results/smoke/scores.json (acceptance 1.12).
- Updated tests/test_runner_smoke.py to assert the 1.12 path, 3 items, and stub adapter.
- Documented hook enablement remains via `make hooks`.

## Next steps (Day 4+)
1. Generate METHODOLOGY.md from docs/metrics.yaml and add CI drift check (1.10).
2. Pin env-eval / env-train lockfiles (1.4) — currently only pyproject.toml.
3. Complete PLAN.md with verbatim Rule 1 / Rule 2 text (1.2) once founder confirms companion text.
4. Founder: select concrete sources + counsel license review (1.6), then ingestion tooling (1.7-1.8) → `corpus-frozen` tag.
5. Founder: expert contracts + rubric delivery (1.14).
6. Only after Week 1 gate (a+b+c): begin Weeks 2-3 gold-set work. Engineer validates IDs/codes only; never reads private_gold text.

## Blockers
- Corpus licensing and expert contracts are founder-owned (1.6, 1.14).
- No private data committed to public repo (denylist + gitignore + CI enforce).

## Gate notes
- G1–G8, freeze F1–F9, Go/No-Go, training isolation, one-shot sealed run: not yet applicable (Week 1).
- Private paths remain exclusively in kouka-private.
- 1.12 acceptance path now demonstrable offline.
