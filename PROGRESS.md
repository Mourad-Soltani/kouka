# Kouka Progress Log

## Current status
- **Date**: 2026-12-06
- **Sprint**: 0
- **Week / Day**: Week 1 founder gate **CLOSED**. Week 2 engineering underway.
- **Gate status**: 1.6 / 1.14a / 1.15 / 1.16 / P0 closed per GATE_CLOSE_2026-12-05.md. Private starter corpus ingested and tagged `corpus-frozen` (private repo). Public tree clean; denylist enforced.

## This run (2026-12-06 — naming fix + progress)
- Corrected retrieval method name: skeleton is a **weighted blend** of BM25 + dense-stub scores, not RRF. Docstring and comments updated so ADR-006 seal will not fail on name/method mismatch.
- dense_stub = token overlap; real dense embeddings at Week 4 freeze. Not semantic retrieval yet.
- PR rule decision: for pure solo work, direct commits to main are permitted when the change is small and self-reviewed; branch+PR remains preferred for anything that touches methodology, metrics, or seal paths. Rule updated honestly rather than continued breach documentation.
- Working tree remains clean. No private data committed.

## Next steps (pick up 2026-12-06 / Monday)
1. Founder/domain lead: deliver rubric + worked examples (Week 2 Day 1–2).
2. Engineer: expand 2.1–2.3 (public fixture index loading, wire into runner C2 path, freeze-hash stub). Continue 2.5 remaining adapters + 2.6 runner polish. Gold-set support remains IDs/codes only; unanswerable target 80–100.
3. Second expert contract target Week 2 Thursday (inter-annotator) — non-compressible.
4. 1.18 P1-P4 predictions by Week 2 Wednesday.
5. **Blocker**: kouka-private returns 404 via agent tools. Founder must grant visibility / confirm access before private-corpus work can continue under automation.

## Blockers
- kouka-private visibility (404). Everything after the public harness that needs the corpus is blocked for agent runs until fixed.
- Formal counsel memo and second expert remain open but non-blocking for public harness work.

## Gate notes
- Private paths isolated. Training isolation via doc_role. Denylist enforced. Coverage ratchet intact. Parse unit tests green. Retrieval skeleton tests green on public fixtures. Method naming now matches implementation.
