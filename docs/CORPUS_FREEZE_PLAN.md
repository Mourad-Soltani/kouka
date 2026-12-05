# Corpus Freeze Planning (Week 1 / 1.6–1.8) — Founder closed 2026-12-05

Owner: Founder (interim) + Domain Lead. Engineer executes ingestion.

## Status: UNBLOCKED
- Sources: public-domain US federal regulatory and filings (ADR-002 default + founder attestation 2026-12-05).
- Formal counsel memo deferred; does not block skeleton freeze.
- Starter set is public-domain by statute; no non-redistributable material in initial freeze.

## Engineer steps (now executable)
1. Prepare public-domain source files in private `corpus/raw/` (or equivalent).
2. Run `scripts/ingest_corpus.py` → normalize, section-segment, doc_ids, anchor_map.json, deterministic SHA-256.
3. Seeded stratified draw (~60% eval_eligible / ~40% train_only).
4. Write corpus_manifest.json; set corpus_version.
5. Run `scripts/verify_corpus_readiness.py`.
6. Tag `corpus-frozen` on kouka-private once checks pass.

## Constraints (unchanged)
- No eval_eligible document may supply >5% of the 580 gold items.
- Gold items cite only eval_eligible documents.
- Training uses train_only only.
- All private paths stay in kouka-private.
