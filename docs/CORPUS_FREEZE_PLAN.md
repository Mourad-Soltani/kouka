# Corpus Freeze Planning (Week 1 / 1.6–1.8)

Owner: Founder + Domain Lead + Counsel (source selection and licensing). Engineer prepares tooling once sources are confirmed.

## Current status
- Sources not yet selected (founder-owned).
- Default per ADR-002: public-domain or permissively licensed regulatory and filings sources.
- Non-redistributable documents (if any) go to auditor under NDA only.

## Planned engineer steps (after founder confirmation)

1. Select concrete sources + counsel license review per document.
2. Build ingestion tooling (private repo):
   - Normalize + section-segment
   - Assign stable `doc_id`
   - Produce `anchor_map.json` (doc_id#section → text span / hash)
   - Re-run must produce identical SHA-256 per doc
3. Seeded stratified draw (~60% eval_eligible / ~40% train_only)
4. Write `corpus_manifest.json` (doc_id, source, license, redistributable, SHA-256, retrieval_date, doc_role)
5. Set `corpus_version`, tag `corpus-frozen` on private repo
6. Public reproduction ships manifest + fetch script only

## Constraints
- No eval_eligible document may supply >5% of the 580 gold items
- Gold items may cite only eval_eligible documents
- Training uses train_only only (structural isolation)
- All private paths remain exclusively in kouka-private

## Next
Founder selects sources → engineer implements ingestion scripts in private repo.
