# PREREGISTRATION (template — to be locked Week 4)

**Status**: TEMPLATE. Must be completed (prompt hashes, judge, predictions) and externally timestamped before any baseline call.

Source of truth for definitions: ENGINEERING_HANDOFF.md §3 (binding) and docs/metrics.yaml.

## Conditions, models and configs
- **C1 (closed-book):** question only, no passages. Scored on correctness, FActScore, abstention, cost, latency. Citation and faithfulness are N/A.
- **C2 (retrieval, headline):** question plus top-8 passages from the frozen retriever. All metrics apply.
- **S (strong baseline):** a frontier model with the same frozen retriever and the same generate, verify, decide, abstain loop as Kouka. The model is its own generator and verifier. Prompts tuned within the equal budget (3 cycles, 2 changes per cycle, on public_dev). Its own tau is calibrated on the calibration split by the same procedure.
- **M1, M2:** the strongest OpenAI and Anthropic models available at pre-registration, pinned to dated snapshots (never aliases). If a stronger model ships before the seal, record it as a limitation and run it as an extra comparator, aggregate-only.
- **Q0:** Qwen 3 32B base at a pinned revision. Re-confirm it is still the best open base, and re-check its license, at Week 4 Day 1.
- **Ablation ladder (same retrieval throughout):** A0 = Q0 + C2; A1 = A0 + LoRA; A2 = A1 + verifier loop; A3 = A2 + abstention (this is Kouka v1).

Configs on public_dev baselines (8): M1-C1, M1-C2, M1-S, M2-C1, M2-C2, M2-S, Q0-C1, A0. Configs on the sealed private_gold run (11): those 8 plus A1, A2, A3.

## Prompt hashes
- Kouka generate: TBD
- Kouka verify: TBD
- Kouka abstain: TBD
- Baseline S: TBD
- Judges: TBD

## Sampling policy
- Runs per item: 4. Run 0 is the deterministic configuration (temperature 0 where supported). Runs 1-3 use temperature 0.7 or the provider equivalent.
- Some reasoning models do not accept a temperature: verify per snapshot at Week 4 Day 1, and where unsupported fix reasoning effort and use distinct seeds if supported. The 4-run structure is unchanged; the actual controls go in RUN_RECORD.md.
- Headline score per item = mean over its 4 runs.
- "One-shot" means one sealed invocation of the full matrix. Transport-level retries (timeouts, 5xx) are allowed with identical parameters, logged, max 3. No retry is allowed after any score has been viewed.

## Judge model
- Primary: third-family (outside OpenAI / Anthropic / Qwen) — TBD
- Second judge (subsample): fourth-family — TBD
- If third-family unavailable: document and downgrade affected metrics to low-confidence

## Metric definitions
Source of truth: `docs/metrics.yaml` (generated into METHODOLOGY.md and harness/metrics/*).
Seven metrics: correctness, citation, faithfulness, FActScore, abstention, cost, latency. See §3.4 for exact wording and row scoring rules.

## Statistical analysis plan
- Per-item scores are averaged over 4 runs, then a paired bootstrap over items (10,000 resamples, fixed seed, stratified by difficulty and answerability) gives a 95% CI on the difference Kouka(A3, C2) minus comparator.
- Primary hypotheses: H1 citation precision vs M1-C2; H2 citation precision vs M2-C2; H3 abstention vs M1-C2; H4 abstention vs M2-C2. Holm-Bonferroni across H1-H4 at family alpha 0.05, using one-sided bootstrap p-values.
- A hypothesis passes only if its improvement is significant after Holm and both guards hold: (a) for abstention, the upper bound of the FPR difference is at most +0.05 (always abstaining must not win); (b) correctness non-inferiority: lower bound of the correctness difference is at least -0.05. Margins are D2 defaults (1.5x cost, +0.05 FPR, -0.05 correctness).
- Secondary H5-H8: the same four tests against M1-S and M2-S. Reported, not gating.
- Cost: comparable means Kouka cost per 1K queries / comparator cost per 1K queries is at most 1.5. Latency ratio reported, not gating.
- Target unanswerable count raised to 80–100 (founder P0 decision 2026-12-05) to restore ~±10 pt power. Always report the actual n and Wilson CI.

## Go/No-Go rule (pre-registered)
- **GO:** H1-H4 all pass, cost ratio at most 1.5 against both M1 and M2, and all integrity checks pass (seal verified, row completeness 100% with every missing row logged, training-isolation overlap = 0, no unlogged deviation from pre-registration).
- **REVIEW:** exactly one of H1-H4 fails, or cost ratio in (1.5, 2.0]. Founder decision recorded in GO_NO_GO.md. No audit fee and no investor release until recorded.
- **NO-GO:** two or more of H1-H4 fail, or cost ratio above 2.0, or any integrity check fails. Stop or pivot. Do not raise on the artifact.

## Predictions P1–P4
(Founder + lead co-write; **draft committed 2026-12-06 — founder signature required by Wednesday Week 2**)

Directional, pre-baseline predictions aligned to primary hypotheses H1–H4. Numbers are engineering drafts for founder review; they are not yet signed.

- **P1 (H1 — citation precision vs M1-C2):** Kouka (A3, C2) citation precision exceeds M1-C2 by ≥ 0.08 absolute on the sealed private_gold set (answerable items only), with the difference significant after Holm across H1–H4.
- **P2 (H2 — citation precision vs M2-C2):** Kouka (A3, C2) citation precision exceeds M2-C2 by ≥ 0.06 absolute under the same scoring and multiplicity control.
- **P3 (H3 — abstention TPR vs M1-C2):** Kouka abstention TPR on unanswerable items exceeds M1-C2 by ≥ 0.15 absolute, with FPR guard (upper bound of FPR difference ≤ +0.05) holding.
- **P4 (H4 — abstention TPR vs M2-C2):** Kouka abstention TPR exceeds M2-C2 by ≥ 0.12 absolute, same FPR guard.

**Founder sign-off:** ______________________ date: __________  
Until signed, these remain drafts. Week 3 Day 1 baselines must not start without a signed copy.

**Power note:** Unanswerable n target 80–100 (P0 decision 2026-12-05) to support ~±10 pt Wilson CI on abstention TPR.

## ZDR fallback (TRIGGERED 2026-12-05)

E6 activated by founder gate-close. C2 headline = Kouka vs S. Incumbents diagnostic only.

## ZDR fallback (if triggered)
If neither OpenAI nor Anthropic offers ZDR at first baseline call:
- C2 headline comparison becomes Kouka vs. baseline S (self-hosted, ZDR-by-construction)
- Incumbents reported as "no-ZDR diagnostic — contaminated on public corpora, not used as primary comparison"
- This downgrade is recorded here before the first baseline call and is not edited after.
