# ADR-005: Verifier strategy — self-verification vs cross-model

**Status:** Accepted (default applied)  
**Date:** 2026-12-02  
**Deciders:** Engineer (default pending founder review)

## Context
Open implementation choice for the Kouka verifier loop (A2/A3 in the ablation ladder, ENGINEERING_HANDOFF.md §3.3).  
The strong baseline S uses the same model as its own generator and verifier.  
For Kouka, a cross-model verifier can reduce self-bias but increases cost and complexity. Deadline aligned with Week 4 pre-registration.

## Decision
Default applied: Kouka A2/A3 use a cross-model verifier (different family from the generator where possible, or a distinct checkpoint). Self-verification remains available as an ablation or for the S baseline. All verifier calls are logged with model_snapshot and included in cost/latency metrics. Prompt hashes recorded at pre-registration.

## Consequences
- Cost model includes extra verifier API/GPU calls.  
- Isolation and seal tooling must cover verifier model snapshot.  
- If cross-model unavailable at freeze, fall back to self-verification and record as limitation in RUN_RECORD.md.  
- Does not affect gold-set authoring or founder gates.
