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


## Exit codes (runner)
| Code | Meaning |
| --- | --- |
| 0 | Success |
| 1 | Generic failure (no items, load error) |
| 2 | **ADR-006 / seal failure** — seal missing when required, or `retriever_config_sha256` in the seal does not match SHA-256 of `docs/retriever_config.yaml` |

**If exit 2:** run `python -c "from harness.runner import verify_retriever_seal; import json; print(verify_retriever_seal(json.load(open('SEAL_MANIFEST.json'))))"`. If the config change is legitimate, re-hash `docs/retriever_config.yaml`, update the seal, and record the change in `scorecard/FROZEN.md` (or RUN_RECORD) before any sealed run. Do not silence exit 2.
