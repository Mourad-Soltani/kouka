# ADR-003: D4 — Gold-set method

**Status:** Accepted (default applied)  
**Date:** 2026-11-29  
**Deciders:** Founder (default)

## Context
Open decision D4. Deadline Week 1 Day 2.  
Affects expert capacity and drafting process for Weeks 2-3.

## Decision
Default applied: 2 experts plus LLM-assisted candidate drafting, every item human-verified, disclosed (`drafted_by` field).

## Consequences
- Drafter model must be outside benchmarked families (GPT, Claude, Qwen).
- Every item records `drafted_by`.
- Human verification of answer and citations is mandatory.
- Capacity plan remains ~45 drafted items per expert per day.
