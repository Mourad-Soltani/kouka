# ADR-006: Retriever config hash pin (Week 1 stub)

**Status:** Accepted — check enforced in harness.runner when --seal is set; config_sha256 value still null until Week 4 freeze  
**Date:** 2026-12-02  
**Deciders:** Engineer (path); value locked Week 4 Day 1 before pre-registration

## Context
Post-certification embarrassment pattern: auditor re-runs with a drifted retriever parameter; numbers do not match; letter delayed. ENGINEERING_HANDOFF requires the retriever frozen by hash before pre-registration (Week 4).

## Decision
- Introduce `docs/retriever_config.yaml` (or private equivalent at freeze) as the single config source.
- At freeze: write `retriever_config_sha256` into the seal manifest and into PREREGISTRATION.md / RUN_RECORD.md.
- Runner refuses sealed runs if the live config hash does not match the sealed value.
- Until Week 4: this ADR + empty/placeholder hash document the pin contract only. No production retrieval runs.

## Consequences
- Costs nothing now; removes the third-most-common post-cert failure mode.
- Private corpus/index hashes remain in kouka-private; public repo holds only the pin contract and public-safe hashes.


## Implementation
- `harness/runner.py`: if `--seal` is provided and the manifest contains `retriever_config_sha256`, compare to SHA-256 of `docs/retriever_config.yaml` and exit 2 on mismatch.
- Tests: `tests/test_adr006_seal.py`.
- Value of `config_sha256` in the yaml remains null until freeze; seals that omit the key skip the check (Week 1 smoke).
