# Kouka Progress Log

## Current status
- **Date**: 2026-11-29
- **Sprint**: 0
- **Week / Day**: Week 1 (scaffold + schema alignment to v2)
- **Gate status**: Smoke path executable. Week 1 gate (corpus frozen + experts contracted + schema validates) still open for founder actions.

## This run (enhance / optimise)
- Aligned `evalset/schema.json` to ENGINEERING_HANDOFF.md §3.2 (full field set, citation pattern, split enum, drafted_by, etc.).
- Expanded `ModelResponse` and adapter interface to the v2 envelope (tokens, latency, cost, raw_sha256, parse_status, retries).
- Hardened `harness/runner.py` smoke path: loads placeholder/sample items, writes structured scores.json, refuses `--mode=final` without seal.
- Added `harness/metrics/correctness.py` and updated citation / abstention stubs to match the seven metrics in §3.4.
- Added unit tests (`tests/test_schema.py`, `tests/test_runner_smoke.py`).
- Tightened `.gitignore` for dual-repo (public vs kouka-private) model.
- Makefile targets: setup / smoke / test / lint.

## Next steps
1. Record ADRs for open decisions D1–D6 (founder).
2. Implement real openai / anthropic adapters behind the ModelAdapter interface (still smoke-only).
3. Corpus acquisition + freeze (1.6–1.8) — founder + counsel.
4. Expert contracts (1.14).
5. Only after Week 1 gate: start Weeks 2–3 gold set.

## Blockers
- Corpus licensing and expert contracts are founder-owned.
- No private data has been committed to the public repo.
