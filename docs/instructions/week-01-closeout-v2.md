# Week 1 Close-out Memo v2 (engineer scaffolding)

**Status**: Scaffold for founder gate (issue #4). Not a substitute for binding PLAN.md.

## Purpose
Track Week 1 readiness so the founder gate checklist has a live document to link.

## Engineer status (2026-12-02)
- E1–E7 + B1–B6 complete.
- Smoke matrix (24-row) tested and now the default `make smoke` target.
- Denylist extended: `evalset/corpus/`, `evalset/anchor_map` + `tests/test_denylist.py`.
- Coverage gate: Makefile + `coverage.yml` with `--cov-fail-under=80` on `harness`.
- ADR-001–005 recorded (defaults applied where deadlines passed).
- PREREGISTRATION.md substantive (template; lock Week 4).

## Founder-owned (block Week 2)
1. **1.6** Corpus sources + counsel license review → then engineer runs private ingest and tags `corpus-frozen`.
2. **1.14** Expert contracts signed; rubric + worked examples delivered.
3. **1.15** PLAN.md binding text. **Do not expand the current placeholder verbatim** — Rule 1(b) arithmetic is wrong (20×$500K×40% = $4M). Use ~30 partners at $500K/40% or ~20 at $750K/40%, or bind only on Rule 1(a) MOU (ADR-001).
4. **1.16** ZDR agreements (or record fallback).
5. **1.17** PR approval for Week 1 engineer work.

## Arithmetic note (must not ship)
Placeholder line: "weighted pipeline ≥ $6M–$10M requires ~20+ partners at ≥$500K expected ACV with ≥40% conversion" → $4M. Correct before binding text is committed.

## Next
Founder closes #4 → Week 2 gold-set validation (IDs/codes only) + retriever freeze path.

## Gate triage (2026-12-02)

| Item | Actually blocks | Target |
| --- | --- | --- |
| 1.6 corpus freeze | Week 2 Day 1 | Monday blocker |
| 1.14a first expert | Week 2 Day 1 | Monday blocker |
| 1.14b second expert | inter-annotator | Week 2 Thursday |
| 1.15 PLAN.md binding | first baseline | Week 2 Friday (hard Week 3 Day 1) |
| 1.16 ZDR | C2 vs incumbents | Week 2 Friday **or E6 fallback** |

**E6:** If OpenAI/Anthropic ZDR is not signed by Week 2 Friday, trigger the PREREGISTRATION ZDR fallback block (C2 headline = Kouka vs S; incumbents diagnostic only). Do not wait on enterprise sales cycles.

**Week 2 engineer rule:** gate closed Friday → gold-set support, defer runner refactor; gate slips → runner refactor.
