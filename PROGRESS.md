# Kouka Progress Log

## Current status
- **Date**: 2026-12-05
- **Sprint**: 0
- **Week / Day**: Week 1 engineering closed. All stacked PRs landed. Founder gate still open.
- **Gate status**: Week 2 Day 1 needs **1.6 + 1.14a**. P0 unanswerable: **(a) 80-100**.

## This run (2026-12-05)
- PR #7 closed as superseded by #8.
- PR #6 merged (run_matrix; CI install fix; no build_full_matrix_rows).
- PR #8 merged (coverage CI no-vllm, floor 65, load_items/row edge tests). Verified no reintroduction of build_full_matrix_rows.
- **main green at floor 65; coverage 73.74% measured on cb0d6cb; no open PRs.**
- Engineer stopped pending founder gate. No new branches.

## Next steps
1. **Founder (weekend):** F2 corpus list → counsel today; F3 expert contract + capacity question; F1a ZDR emails; post 1.16 decision on #4; update Issue #4 body.
2. **Engineer next:** only after gate close (1.6 + 1.14a) → private ingestion 1.7–1.8, then gold-set support (IDs/codes only; unanswerable 80–100). Do not invent gold items.
3. If gate slips Monday: do not compress Week 2; slip Week 2/8/12 and say so on #4.

## Blockers
- Founder: 1.6 (corpus to counsel), 1.14a (expert + capacity)

## Gate notes
- No private data in public. Trees clean. Coverage ratchet 65 (measured ~74%). Private tooling ready. Respect training isolation and denylist.
