# Kouka Engineering Handoff v2: Sprint 0 through Sprint 4

Audience: dev team lead and engineers. Supersedes v1. Companion docs: /PLAN.md (governance), METHODOLOGY.md (metric definitions, generated from docs/metrics.yaml), PREREGISTRATION.md (hypotheses and predictions, locked in Week 4).

This is the execution spec. Every step has an action and an acceptance test. If a step is ambiguous, the ambiguity is a bug in this document: flag it, do not improvise. Everything v1 delegated to unattached guides is defined inline in Section 3.

This is not the valuation ladder, the governance rules, or the strategic rationale (see /PLAN.md). It contains no valuation claims. Engineering builds artifacts; the ladder prices them.

## 1. What changed from v1

| Area | v1 defect | v2 resolution |
| --- | --- | --- |
| Kill criterion | Checked after Week 10, after audit spend and investor release | Pre-registered Go/No-Go gate at Week 8 Day 5; audit fee and investor release trigger on Go |
| private\_gold leakage | Baselines on all 430 items in Week 3; per-item baseline outputs published; items sent to providers with no retention terms; set reused for Sprint 2 tuning and CI | Baselines on private\_gold run only inside the sealed run; per-item outputs published for public\_dev only; zero-data-retention (ZDR) terms required; separate regression split; private\_gold refreshed per certified major version |
| Retrieval dependency | Retriever built Week 4 but needed by Week 3 baselines | Built Weeks 2-3, frozen by hash before pre-registration |
| Undefined terms | C1/C2, freeze criteria, certification scope lived in unattached guides | Defined inline (Sections 3, 9, 10) |
| Judge protocol | Impossible: no judge can be outside all judged model families | Third-family primary judge, fourth-family second judge |
| Rule 1(b) | Arithmetic unreachable (8-10 partners at $25K-$500K ACV cap unweighted pipeline at $5M) | Open decision D1 with a safe default |
| Gold set | 1 expert at about 3 min/item, no corpus task, conflicting unanswerable counts | 2 experts, 2 weeks, corpus task in Week 1, exact split table |
| Freeze | Gitignored prompts/config/LoRA not covered by the git tag | Private repo, hash-addressed artifact store, seal manifest, runner refuses without verified seal |
| Fairness and statistics | Baselines untuned, no ablation, no confidence intervals | Strong baseline S, ablation ladder, equal tuning budget, paired bootstrap with Holm correction |
| Schedule | Zero slack, overloaded Weeks 4 and 5 | 12 weeks, overloaded weeks split, buffers added |
| Calibration | 20 + 15 items, 0.02 sweep steps | 60 + 40 items, bootstrap CI on tau |
| Run protocol | Temperature assumed settable on reasoning models; model aliases; no raw-output archive | Sampling controls verified per snapshot, dated snapshots, hashed raw-response archive |
| Silent bugs fixed | Error code C1 collided with condition C1; abstention comparison gameable by always abstaining; public\_dev had no unanswerable items; n==430 check; RRF weights ambiguous; no answer-correctness metric though the guard needs it | Codes renamed E-\*; FPR guard added; 20 unanswerable added to public\_dev; n==360; BM25 0.4 / dense 0.6; correctness added as 7th metric |
| Sprints 1-3 | Streaming vs verify-then-strip, no SRE in Sprint 1, report tooling late, SOC 2 timeline infeasible, CI gate inside noise | Resolved in Sections 11-13 |

## 2. Open founder decisions

Each decision has a default. If unanswered by its deadline, the default applies and is recorded as an ADR.

| ID | Decision | Default | Deadline |
| --- | --- | --- | --- |
| D1 | Rule 1(b) threshold. Options: lower it; count 3-year TCV; expand to 25-30 partners; drop 1(b) and rely on a signed MOU | Binding test is at least 1 signed MOU with conversion price. Weighted pipeline is reported, non-binding | Week 1 Day 2 |
| D2 | Statistical thresholds (Section 3.6): cost ratio, FPR guard, correctness margin | 1.5x, +0.05, -0.05 | Week 4 Day 1 |
| D3 | Corpus sources and licensing | Public-domain or permissively licensed regulatory and filings sources | Week 1 Day 2 |
| D4 | Gold-set method | 2 experts plus LLM-assisted candidate drafting, every item human-verified, disclosed | Week 1 Day 2 |
| D5 | Auditor shortlist (6-8 named individuals) and scoping retainer | Shortlist by Week 5 Day 1; retainer signed by Week 7 | Week 5 Day 1 |
| D6 | Cash budget (Section 4) | Approve the indicative range after quotes | Week 1 Day 5 |

## 3. Binding definitions

### 3.1 Splits (exact counts)

| Split | Answerable | Unanswerable | Total | Visibility | Use |
| --- | --- | --- | --- | --- | --- |
| public\_dev | 100 | 20 | 120 | Public | Iteration, error analysis, baseline prompt tuning, reproduction |
| calibration | 60 | 40 | 100 | Private | Tau selection only |
| private\_gold | 300 | 60 | 360 | Private, sealed | Certification, one sealed run |
| regression | 60 | 20 | 80 | Private | Authored in Sprint 1 Weeks 1-3. Post-Sprint-0 iteration and CI gate. Never used for certification |

Sprint 0 authors 580 items (460 answerable, 120 unanswerable). Items are item-level disjoint across splits and also checked for near-duplicates (Section 6). Every corpus document is tagged `doc_role: eval_eligible` or `train_only` at corpus freeze (Week 1). Gold items may cite only eval\_eligible documents. LoRA training uses train\_only documents only. This makes training-data isolation structural, not just a hash check.

### 3.2 Gold item schema

Fields: `id`, `split`, `question`, `answerable` (bool), `difficulty` (easy, medium, hard; answerable only), `gold_answer`, `answer_variants[]`, `required_citations[]`, `acceptable_citations[]`, `unanswerable_type` (unanswerable only), `author`, `reviewer`, `drafted_by` (human or model id), `corpus_version`. Citation format is `doc_id#section` and must resolve in anchor\_map.json. Rules: required\_citations is a subset of acceptable\_citations; unanswerable items have empty required\_citations.

### 3.3 Conditions, models and configs

- **C1 (closed-book):** question only, no passages. Scored on correctness, FActScore, abstention, cost, latency. Citation and faithfulness are N/A.
- **C2 (retrieval, headline):** question plus top-8 passages from the frozen retriever. All metrics apply.
- **S (strong baseline):** a frontier model with the same frozen retriever and the same generate, verify, decide, abstain loop as Kouka. The model is its own generator and verifier. Prompts tuned within the equal budget (3 cycles, 2 changes per cycle, on public\_dev). Its own tau is calibrated on the calibration split by the same procedure.
- **M1, M2:** the strongest OpenAI and Anthropic models available at pre-registration, pinned to dated snapshots (never aliases). If a stronger model ships before the seal, record it as a limitation and run it as an extra comparator, aggregate-only.
- **Q0:** Qwen 3 32B base at a pinned revision. Re-confirm it is still the best open base, and re-check its license, at Week 4 Day 1.
- **Ablation ladder (same retrieval throughout):** A0 = Q0 + C2; A1 = A0 + LoRA; A2 = A1 + verifier loop; A3 = A2 + abstention (this is Kouka v1).

Configs on public\_dev baselines (8): M1-C1, M1-C2, M1-S, M2-C1, M2-C2, M2-S, Q0-C1, A0. Configs on the sealed private\_gold run (11): those 8 plus A1, A2, A3.

### 3.4 Metrics (seven)

1. **Correctness:** answer equivalent to gold\_answer or an answer\_variant (judge-scored, with exact-match shortcut). Answerable items only.
2. **Citation:** precision = correct cited source\_ids / all cited source\_ids (correct = in acceptable\_citations); recall = required\_citations cited / required\_citations. Programmatic, no judge. Claim-to-source mapping is judge-scored and secondary.
3. **Faithfulness:** RAGAS faithfulness against retrieved passages (C2 only).
4. **FActScore:** atomic-claim support against the corpus, splitter version pinned.
5. **Abstention:** positive class = unanswerable (should abstain). TPR = abstained / unanswerable items. FPR = abstained / answerable items. Wilson 95% CI reported for TPR.
6. **Cost:** fully loaded cost per 1K queries. API price table with effective date; GPUs amortized at stated utilization; retrieval and every verifier call included.
7. **Latency:** end-to-end p50 and p95 per query, warm model, concurrency 1, hardware recorded.

Row scoring rules (pre-registered): on answerable items, an abstention or failed parse scores 0 on correctness, citation precision and citation recall. On unanswerable items only abstention is scored; a non-abstaining response is a miss. A failed parse (after the single repair pass) counts as not abstained.

### 3.5 Run matrix

Each item, each config: 4 runs. Run 0 is the deterministic configuration (temperature 0 where supported). Runs 1-3 use temperature 0.7 or the provider equivalent. Some reasoning models do not accept a temperature: verify per snapshot at Week 4 Day 1, and where unsupported fix reasoning effort and use distinct seeds if supported. The 4-run structure is unchanged; the actual controls go in RUN\_RECORD.md. Headline score per item = mean over its 4 runs.

Row counts: public\_dev baselines = 120 items x 8 configs x 4 runs = 3,840 rows. Dry-run on 5 items = 5 x 8 x 4 = 160 rows. Sealed private\_gold run = 360 x 11 x 4 = 15,840 rows, of which 8,640 are frontier-API rows (6 configs x 1,440) and 7,200 are local rows. S rows make multiple API calls each; budget on calls, not rows.

"One-shot" means one sealed invocation of the full matrix. It does not mean one call per item. Transport-level retries (timeouts, 5xx) are allowed with identical parameters, logged, max 3. No retry is allowed after any score has been viewed.

### 3.6 Statistical analysis plan

- Per-item scores are averaged over 4 runs, then a paired bootstrap over items (10,000 resamples, fixed seed, stratified by difficulty and answerability) gives a 95% CI on the difference Kouka(A3, C2) minus comparator.
- Primary hypotheses: H1 citation precision vs M1-C2; H2 citation precision vs M2-C2; H3 abstention vs M1-C2; H4 abstention vs M2-C2. Holm-Bonferroni across H1-H4 at family alpha 0.05, using one-sided bootstrap p-values.
- A hypothesis passes only if its improvement is significant after Holm and both guards hold: (a) for abstention, the upper bound of the FPR difference is at most +0.05 (always abstaining must not win); (b) correctness non-inferiority: lower bound of the correctness difference is at least -0.05. Margins are D2 defaults.
- Secondary H5-H8: the same four tests against M1-S and M2-S. Reported, not gating. They set positioning: if Kouka does not beat S, the claim is cost and deployability, not model quality.
- Cost: comparable means Kouka cost per 1K queries / comparator cost per 1K queries is at most 1.5 (D2 default). Latency ratio reported, not gating.
- With 60 unanswerable items, abstention TPR carries roughly plus or minus 10 points of uncertainty at 95%. Always report it that way.

### 3.7 Go/No-Go rule (pre-registered)

- **GO:** H1-H4 all pass, cost ratio at most 1.5 against both M1 and M2, and all integrity checks pass (seal verified, row completeness 100% with every missing row logged, training-isolation overlap = 0, no unlogged deviation from pre-registration).
- **REVIEW:** exactly one of H1-H4 fails, or cost ratio in (1.5, 2.0\]. Founder decision recorded in GO\_NO\_GO.md. No audit fee and no investor release until recorded.
- **NO-GO:** two or more of H1-H4 fail, or cost ratio above 2.0, or any integrity check fails. Stop or pivot. Do not raise on the artifact.

### 3.8 Error codes

E-R1 retrieval miss (required passage not in top-8); E-G1 generation unfaithful; E-V1 verifier false accept; E-V2 verifier false reject; E-C1 citation mapping error; E-A1 abstention error.

## 4. Team and budget

| Role | FTE | Weeks | Notes |
| --- | --- | --- | --- |
| Tech lead / engineer | 1.0 | 1-12 | Harness, retrieval, reliability core, seal tooling |
| Domain lead | 0.25 | 1-12 | Rubric, adjudication, auditor Q&A |
| Domain experts A and B (contractors) | 0.25 each in Week 1; 1.0 each in Weeks 2-3 | 1-3 | Independent authors and cross-annotators |
| Second engineer | 1.0 | 4-12 | Hiring starts Week 1. If not hired by Week 3 Day 5, engage an ML contractor for Weeks 4-8 |
| Founder | n/a | 1-12 | Corpus licensing, auditor, design partners |
| Counsel | as needed | 1, 5, 9 | Corpus licenses, ZDR terms, NDA and reliance clause |

Cash budget (indicative; replace with quotes by Week 1 Day 5, decision D6):

| Line | Indicative |
| --- | --- |
| Domain experts | $16K-$40K |
| API spend (baselines, tuning, judges, sealed run) | $2K-$8K |
| GPUs (32B LoRA training, eval serving) | $3K-$10K |
| Auditor (scoping retainer Weeks 5-7, balance on Go) | $15K-$40K |
| Counsel | $5K-$15K |
| Corpus licensing | $0-$20K |
| **Total cash** | **$41K-$133K** |

Excludes salaries and founder time. v1's $25K-$60K figure cannot cover these lines and is withdrawn. Hard stop: any single line exceeding 1.5x its quote pauses spend pending founder approval.

## 5. Sprint 0 timeline (12 weeks)

| Week | Content | Exit gate |
| --- | --- | --- |
| 1 | Scaffold, governance, schema, corpus acquisition and freeze, smoke test | Corpus frozen, schema validates, experts contracted |
| 2-3 | Gold set with 2 experts; engineer builds retriever, adapters, metrics, seal tooling | Gold-set gates G1-G8 pass; splits frozen |
| 4 | Pre-registration, public\_dev baselines, judge setup, retriever freeze | Pre-registration committed and externally timestamped before any baseline call |
| 5-6 | Kouka v1: training data, LoRA, verifier, pipeline, calibration; baseline tuning in parallel | Isolation clean; tau selected |
| 7 | Iteration (max 3 cycles), freeze, seal, external timestamp | All nine freeze criteria met |
| 8 | Sealed private\_gold run, scoring, scorecard, Go/No-Go | GO\_NO\_GO.md recorded |
| 9 | Reproduction package, auditor engagement (on Go), partner pipeline | Package runs clean; NDA signed |
| 10-12 | Auditor reproduction, certification letter, staged releases | Signed letter (may land Week 13) |

Buffers: Week 4 Days 1-2 absorb gold-set overflow; Week 12 absorbs auditor slip. No other float exists, so treat 12 weeks as the plan, not a stretch. Auditor scoping (no private data) runs in Weeks 5-7 so Week 9 starts at full speed.

## 6. Weeks 1-3: foundations and gold set

### Week 1: scaffold, governance, corpus freeze

Owner: tech lead. Support: founder and counsel (licensing), domain lead (source selection).

**Days 1-2: repos and governance**

| Step | Action | Acceptance |
| --- | --- | --- |
| 1.1 | Create public repo `kouka` and private repo `kouka-private` with a hash-addressed artifact store (DVC or LFS, object lock on) | Both clone; `make setup` clean in each |
| 1.2 | Write PLAN.md verbatim: ladder, Rule 1 (text per D1), Rule 2, open-source split | Binding text, not paraphrase |
| 1.3 | All private paths live only in `kouka-private`: private\_gold, calibration, regression, corpus, prompts, config, finetune. Public repo gets a pre-commit hook and CI check failing on those path patterns and on any file whose SHA-256 is on a private denylist | A test commit of a dummy private file is blocked |
| 1.4 | Pin dependencies in two lockfile environments: `env-eval` (harness, ragas, factscore, provider SDKs, scipy, pytest, retrieval deps) and `env-train` (vllm, transformers, peft, retrieval deps). Containers pinned by image digest | Both install from lockfile; `make test` passes. Reason: vllm and ragas pins routinely conflict |
| 1.5 | Record D1, D3, D4 as ADR-001 to ADR-003 | ADRs committed |

**Days 2-5: corpus**

| Step | Action | Acceptance |
| --- | --- | --- |
| 1.6 | Select sources; confirm license per document; flag non-redistributable ones | Counsel sign-off; license recorded per doc |
| 1.7 | Ingest, normalize, section-segment; assign doc\_ids; build anchor\_map.json | Re-running ingestion reproduces identical SHA-256 for every doc |
| 1.8 | Tag each doc `eval_eligible` (about 60%) or `train_only` (about 40%) by seeded stratified draw; write corpus\_manifest.json (doc\_id, source, license, redistributable, SHA-256, retrieval date, doc\_role); set corpus\_version; tag `corpus-frozen` | Tag exists; no eval\_eligible document could supply more than 5% of the 580 items |

The public reproduction ships the manifest plus a fetch script. Non-redistributable documents go to the auditor under NDA.

**Days 3-5: schema, interfaces, smoke test**

| Step | Action | Acceptance |
| --- | --- | --- |
| 1.9 | Write evalset/schema.json per Section 3.2 | Validates a hand-authored sample; rejects 5 malformed fixtures |
| 1.10 | Metric docstrings in harness/metrics/\*.py and METHODOLOGY.md both generated from docs/metrics.yaml (Section 3.4 verbatim) | CI diff check passes; they cannot drift |
| 1.11 | harness/adapters/base.py: `ModelAdapter.generate(question, passages) -> ModelResponse` with answer\_json, raw\_text, raw\_sha256, model\_snapshot, params, tokens\_in/out, latency\_ms, cost\_usd, parse\_status, retries | Interface and dataclass tests pass |
| 1.12 | Implement openai adapter; 3 placeholder items (flagged `placeholder: true`, excluded from every split) on a stub corpus | `python -m harness.runner --evalset=placeholder --models=m1 --condition=c2` writes baselines/results/smoke/scores.json |
| 1.13 | Write README.md and the VALIDATION.md template (agreement table, rejection log, kappa) | Committed |
| 1.14 | Expert contracts (IP assignment, confidentiality, no reuse of items); deliver rubric and worked examples; counsel drafts the ZDR checklist for providers and judges | Signed; rubric delivered |

**Week 1 gate (v2):** Week 2 starts when (a) the `corpus-frozen` tag exists, (b) the schema validates, (c) both experts are contracted and hold the rubric. The smoke test must pass by Week 2 Day 2. The Week 1 smoke test no longer blocks the experts.

Risk: building every adapter before the smoke test. One adapter and three items is enough; the rest is volume.

### Weeks 2-3: gold-set construction (bottleneck)

Owners: experts A and B author. The engineer validates and builds harness components. The engineer must not write gold items, and nobody on the engineering team reads private\_gold text: validation reports show item IDs and rule codes only.

Capacity: 580 accepted items at a 15% rejection ceiling means about 690 drafted. Eight authoring days x 2 experts = 16 expert-days, so about 45 drafted per expert per day (roughly 10 minutes per item). That rate is feasible only with LLM-assisted candidate drafting plus full human verification of every answer and citation (D4). The drafter must be outside the benchmarked families (GPT, Claude, Qwen), and each item records `drafted_by`. If D4 resolves to human-only authoring, add experts or shrink private\_gold; do not compress review.

| Day | Experts A and B | Engineer |
| --- | --- | --- |
| W2 Mon | Joint calibration session on 10 worked items; settle answerability boundary and tier definitions | Finish ingestion tooling; write `scripts/validate_evalset.py` |
| W2 Tue-Fri | Author in batches by Section 3.1 quotas, spread across tiers | Daily validation (IDs and codes only) by 5pm; build retriever (2.1-2.3) |
| W3 Mon-Wed | Finish authoring; all unanswerable items; self-review | Adapters, parse, metrics, runner (2.4-2.8) |
| W3 Thu | Blind cross-annotation: each expert independently answers 25 of the other's items (50 total: 35 answerable across tiers, 15 unanswerable) | Compute agreement metrics |
| W3 Fri | Adjudicate disagreements with the domain lead | `scripts/build_splits.py` with fixed seed; finalize VALIDATION.md |

`validate_evalset.py` checks: schema; required subset of acceptable; every citation resolves in anchor\_map and points to an eval\_eligible doc; unique IDs; unanswerable items have no required citations; near-duplicate questions (embedding cosine at least 0.90) within and across splits, flagged for human resolution.

**Quality gates (non-compressible)**

| Gate | Requirement |
| --- | --- |
| G1 | Counts match Section 3.1 for public\_dev, calibration, private\_gold |
| G2 | 100% schema-valid; required subset of acceptable for every item |
| G3 | Difficulty within plus or minus 10 points of 20/50/30 (easy/medium/hard) in each split |
| G4 | Cross-annotation: answer equivalence at least 85%, citation agreement at least 80%, answerability agreement at least 90%, kappa at least 0.75 on the answerability label |
| G5 | Rejection at most 15% of drafted, every rejection logged with reason |
| G6 | Every required\_citation resolves to a real doc\_id#section in an eval\_eligible doc |
| G7 | public\_dev stratified with seed recorded; no near-duplicate pairs across public\_dev, calibration, private\_gold |
| G8 | LLM-assisted drafting disclosed per item and summarized in VALIDATION.md |

If G4 fails: adjudicate, revise the rubric, draw a fresh 50-item sample, retry once. A second failure means the gold set is not certifiable: stop. If authoring falls short, the schedule slips by a day into Week 4 Days 1-2; the cross-annotation never compresses. A late gold set is recoverable; a bad one invalidates the scorecard.

**Engineer build list for Weeks 2-3** (idle capacity, now used)

| Step | Action | Acceptance |
| --- | --- | --- |
| 2.1 | `reliability-core/retrieval.py`: hybrid BM25 (weight 0.4) plus dense (weight 0.6) with reciprocal rank fusion (k=60), top-8, chunks of 512 tokens with 64 overlap, each chunk inside a single doc\_id#section; pinned embedding model revision; exact (non-approximate) dense search with fixed seeds | Index build is deterministic |
| 2.2 | Compute `retriever_config_hash` = SHA-256 of canonical config, embedding model revision, index build hash, corpus\_version | Hash recorded; rebuild reproduces it |
| 2.3 | 5 known queries retrieve the expected passage in top-8 (fixtures outside all splits) | Tests pass |
| 2.4 | `harness/parse.py`: fence-strip, json.loads, one repair pass, `parse_status` | Unit tests pass on 10 fixtures (valid, fenced, malformed, empty, truncated, extra keys, wrong types, nested fences) |
| 2.5 | Adapters: anthropic, local Qwen (vLLM), judge adapters | All return schema-valid ModelResponse |
| 2.6 | `harness/runner.py`: config, item, run loops with interleaved ordering, checkpointing, logged transport retries | 5-item dry run produces exactly 160 rows |
| 2.7 | Metric modules with unit tests (citation tested on 5 hand-scored items); cost and latency with an effective-dated price table | Tests pass; cost/1K and p95 reported for the dry run |
| 2.8 | Seal tooling: `build_seal.py` (manifest of every file hash), `verify_seal.py`; `--mode=final` refuses to decrypt or load private\_gold unless the seal verifies | Tampering with any sealed file makes the runner refuse |

Week 2 gate: first validation batch passes by Tuesday; the smoke test passes by Day 2. Week 3 gate: Gates G1-G8 pass, splits frozen, retrieval built and hashed. Retrieval is not tuned on private data; it may be tuned on public\_dev only until the pre-registration commit (Week 4).

## 7. Weeks 4-6: pre-registration, baselines, Kouka v1

### Week 4: pre-registration and public\_dev baselines

Owner: tech lead, plus second engineer if onboarded. Days 1-2 also absorb any gold-set overflow.

**Day 1: spike and pinning**

| Step | Action | Acceptance |
| --- | --- | --- |
| 4.1 | Spike on the 5 placeholder items (the only eval-free calls allowed before pre-registration): per candidate snapshot, record supported sampling controls (temperature, reasoning effort, seed), structured-output support, rate limits, ZDR availability | Table in baselines/RUN\_RECORD.md |
| 4.2 | Pin M1, M2 (strongest available at this date, dated snapshots) and Q0 revision; confirm Qwen license. Select the primary judge from a family outside GPT, Claude and Qwen, and a second judge from a fourth family | judge\_model and snapshot IDs recorded |
| 4.3 | Obtain written ZDR and no-training terms for every provider and judge that will see private\_gold. No terms, no private\_gold calls to that provider: substitute or self-host the judge | Terms filed in RUN\_RECORD.md |
| 4.4 | Confirm the retriever\_config\_hash used by every C2 and S config is the single frozen hash (one code path). Report recall@8 of required citations on public\_dev. If below 70%, investigate corpus or anchor issues before baselines. Do not tune on private data | Hash match recorded |
| 4.5 | Settle D2 (statistical thresholds) | ADR committed |

**Days 1-2: pre-registration (before any eval call)**

| Step | Action | Acceptance |
| --- | --- | --- |
| 4.6 | Write initial prompts: `harness/prompts/{system,c1_user,c2_user,s_generate,s_verify}.md`; compute SHA-256 of each | Hashes recorded |
| 4.7 | Write `scorecard/PREREGISTRATION.md`: configs, snapshots, initial prompt hashes, sampling policy with the actual controls from 4.1, row scoring rules, judges and judge-prompt hashes, metric definitions, statistical plan (3.6), hypotheses H1-H8, Go/No-Go rule (3.7), parse and retry policy, cost formula, tuning budget, deviation policy (every deviation logged with reason and timestamp), predictions P1-P4 (each states metric, comparator, direction and magnitude) | Committed with hashes |
| 4.8 | External timestamp: push to the public remote and attach an OpenTimestamps proof | **Gate: no baseline call on any eval item until this commit and proof exist** |

**Days 3-5: baselines and judges**

| Step | Action | Acceptance |
| --- | --- | --- |
| 4.9 | Implement cost and latency accounting with the effective-dated price table | Dry run reports cost/1K and p95 |
| 4.10 | Run public\_dev baselines: 8 configs x 120 items x 4 runs = 3,840 rows | baselines/results/{m1,m2,q0}/ complete; every parse failure logged |
| 4.11 | Faithfulness (RAGAS) and FActScore with pinned library and splitter versions | Deterministic on a 10-item fixture |
| 4.12 | Judge protocol: both judges are outside every judged family by construction. `judge_model` and `judge_prompt_hash` in every scored row. Domain lead hand-labels a 50-item stratified subsample; judge-vs-human kappa and judge-vs-judge kappa both at least 0.60 per judge-scored metric, else that metric is flagged low-confidence on the scorecard | Kappas reported |
| 4.13 | Score public\_dev; complete `baselines/RUN_RECORD.md` (price table with effective date, snapshots, prompt hashes, judge config, sampling controls, ZDR terms) | An auditor can reproduce from this file alone |

Budget check: pause and investigate if any model's spend passes 1.5x the dry-run extrapolation.

**Parallel baseline tuning (Weeks 4-6, second engineer):** each frontier model gets the same budget as Kouka: at most 3 cycles, at most 2 changes per cycle, on public\_dev, covering its C1, C2 and S prompts and its own tau. Logged in `baselines/ITERATION_LOG.md`. Baseline prompts freeze at Week 7 Day 1.

Week 4 gate: pre-registration committed and timestamped before any call; public\_dev baselines complete; kappas reported; predictions untouched. Risk: a provider incident corrupts a public\_dev batch. Re-run only that batch with identical parameters and log it as a transport retry; never the whole matrix.

### Week 5: training data, LoRA, verifier

| Step | Action | Acceptance |
| --- | --- | --- |
| 5.1 | Assemble training QA from train\_only documents only. Generator: an open-weights model whose license permits training use, or human authoring. Do not use outputs of any provider whose terms bar training competing models (counsel confirms). No customer data | `training_set.jsonl` with source doc IDs per item |
| 5.2 | Isolation checks, all must show zero overlap: (a) exact SHA-256 of normalized question and answer against public\_dev, calibration, private\_gold (and regression when authored); (b) near-duplicate: 8-gram Jaccard at least 0.5 or question-embedding cosine at least 0.85 against any eval item, removed on hit; (c) document level: training documents intersect documents cited by any eval item = empty | Exclusion manifest and isolation report written to TRAINING\_RECORD.md with hashes. **If any overlap is above 0, stop and rebuild. This is the most important gate in Sprint 0** |
| 5.3 | `lora_config.yaml`: Qwen 3 32B, LoRA rank 16, alpha 32, targets q/k/v/o/gate/up/down, learning rate 1e-4 cosine, 2-3 epochs, early stop on held-out loss from held-out train\_only documents (never eval data), bf16 with QLoRA fallback if memory-bound, fixed seeds. GPUs reserved since Week 1 | Config committed |
| 5.4 | Train; record the held-out loss curve; write TRAINING\_RECORD.md (training-set hash, exclusion-manifest hash, LoRA checkpoint hash, base-model revision, seed, hardware) | Committed |
| 5.5 | `prompts/generate.md` (atomicity: one factual claim per sentence, each with a source\_id) and `prompts/verify.md` (labels SUPPORTED, PARTIAL, UNSUPPORTED, WRONG\_SOURCE); hash both into config.yaml | Hashes recorded |
| 5.6 | `verifier.py`: decompose into claims; check each against its cited passage; cross-check the top-2 other retrieved passages. Decision rule: SUPPORTED, keep; WRONG\_SOURCE with a SUPPORTED alternative, re-map; PARTIAL or UNSUPPORTED, one re-prompt for that claim; still failing, strip | 20 hand-crafted (claim, passage, expected label, expected decision) fixtures pass, including adversarial near-misses |
| 5.7 | `schemas/{answer,abstain}.json`: source\_id pattern `^[A-Za-z0-9_-]+#[A-Za-z0-9._-]+$` and membership in anchor\_map | Pydantic rejects malformed source\_id |

Week 5 gate: isolation clean, LoRA checkpoint hashed, verifier fixtures pass.

### Week 6: pipeline and calibration

| Step | Action | Acceptance |
| --- | --- | --- |
| 6.1 | `pipeline.py`: retrieval, generation, parse, verify, decide, abstain, with a trace at every stage and per claim; deterministic given the seed | 10 public\_dev items give schema-valid output plus trace |
| 6.2 | `abstention.py`: confidence = 0.4 x retrieval\_sufficiency + 0.6 x verification\_pass\_rate. Definitions go into METHODOLOGY.md before calibration. retrieval\_sufficiency = clip((mean top-3 dense cosine minus a) / (b minus a), 0, 1), where a and b are the 5th and 95th percentiles of that mean over training-set questions (never eval). verification\_pass\_rate = mean over claims of first-pass label scores (SUPPORTED 1, PARTIAL 0.5, UNSUPPORTED 0, WRONG\_SOURCE 0); zero claims scores 0 | Confidence is in \[0,1\] on all fixtures |
| 6.3 | Run A3 and each S config on calibration (60 answerable, 40 unanswerable); record confidence and the answerable label per item | `calibration/results.jsonl` |
| 6.4 | Sweep tau 0.00 to 1.00 in 0.02 steps. Rule: abstain when confidence is below tau; positive class is unanswerable. Select the largest tau with TPR at least 0.80 and FPR at most 0.10 (at most 6 false abstentions of 60). Report 1,000-resample bootstrap CIs for tau, TPR and FPR. If no tau is feasible, the pre-registered fallback is the tau maximizing TPR subject to FPR at most 0.10, flagged target missed on the scorecard | `calibration/THRESHOLD.json` with full curve, selection, CIs and hash |
| 6.5 | Run ladder A0-A3 on public\_dev; score all seven metrics | `baselines/results/kouka_v1/public_dev_scores.json`, produced by the same code path that will run private\_gold |

Tau is final only for the final config. Any verifier-affecting change in Week 7 re-selects tau on calibration only. Week 6 gate: pipeline runs end to end, trace present for every claim, tau selected, ladder row produced. Risk: verifier self-verification bias is accepted for v1 and recorded as a limitation (S shares it, so the comparison stays fair). The fix is a Sprint 2 experiment, not a Sprint 0 change.

## 8. Weeks 7-8: iterate, freeze, sealed run

### Week 7: iteration and freeze

**Day 1: error analysis**

| Step | Action | Acceptance |
| --- | --- | --- |
| 7.1 | Replay traces for a 30-item stratified failure sample from public\_dev; assign codes E-R1 to E-A1 | 30 items coded |
| 7.2 | Failure distribution table | Top failure code identified |
| 7.3 | Freeze baseline prompts and baseline taus (their equal tuning budget is spent) | Hashes recorded |

**Days 2-4: at most 3 iteration cycles**

1. Pick at most 2 changes from the allowed list: prompt wording, verifier cross-check top-n, partial re-prompt logic, confidence weights, schema tightening.
2. Implement; record new prompt hashes.
3. Re-run public\_dev; diff all seven metrics.
4. If the change touches the verifier or confidence, re-select tau on calibration only.
5. Log before/after and keep or revert in `reliability-core/ITERATION_LOG.md`.

Not allowed: retrieval config, LoRA retraining, corpus, splits, using calibration for anything but tau, any contact with private\_gold. Convergence: no metric moves more than 2 points between the last two cycles. At n=120 a 2-point move is inside noise, so this is a stopping rule, not a claim. If not converged after 3 cycles, freeze anyway and report the residual error profile.

**Day 5: freeze** per Section 9.

Week 7 gate: nine freeze criteria met, signed tags exist, external timestamp requested.

### Week 8: sealed private\_gold run and Go/No-Go

| Step | Action | Acceptance |
| --- | --- | --- |
| 8.1 | Pre-flight checklist: seal verifies; external timestamp confirmed; private\_gold hash matches the manifest; ZDR terms on file for every provider and judge; budget caps at 1.5x estimate; GPUs reserved; checkpoint and resume tested on placeholders; no engineer has per-item private\_gold access | Every item checked and signed |
| 8.2 | `python -m harness.runner --mode=final --seal=SEAL_MANIFEST.json`: one invocation covering all 11 configs x 360 items x 4 runs (15,840 rows), interleaved order from the seeded shuffle in the manifest. Resume from checkpoint after an outage is allowed and logged. No parse retry beyond the single repair pass | `RUN_SEAL.json` with `sealed: true` |
| 8.3 | Archive every raw response encrypted with its hash. Engineering sees aggregates only; per-item private\_gold outputs go to the auditor | Archive hash recorded |
| 8.4 | Judge scoring under ZDR terms or self-hosted; second judge on the 50-item subsample | judge\_model and judge\_prompt\_hash in every row |
| 8.5 | Post-run validation: every (config, item, run) row present or logged as a failure; 360 items per config; parse-failure rate per config reported; `sha256sum` of all results committed | All checks pass |
| 8.6 | `harness/report.py` generates the scorecard: (a) headline C2 comparison with CIs, Holm p-values and guards; (b) C1 diagnostic; (c) ablation ladder; (d) strong baseline S, secondary; (e) provenance and limitations | Produced by script, not by hand |
| 8.7 | Score predictions P1-P4 as hit, miss or unknown | Predictions unedited |
| 8.8 | Day 5: apply Section 3.7 mechanically; write `GO_NO_GO.md` | Decision recorded. Anything other than GO halts audit fee, investor release and partner result claims |

Week 8 gate: one-shot rule honored, scorecard generated by script, decision recorded. If the run overruns Day 3, scoring compresses and the decision may slide to Week 9 Day 1; nothing else moves. A re-run after seeing results is forbidden: a sealed run with honest residual errors is the artifact. If the run is invalidated by an integrity failure (not by a bad result), the founder may authorize one re-seal under a new tag, disclosed on the scorecard.

## 9. Freeze and seal specification

**Nine freeze criteria (all required)**

| ID | Criterion |
| --- | --- |
| F1 | Every prompt (Kouka, baselines, judges) hashed and recorded |
| F2 | retriever\_config\_hash unchanged since the pre-registration commit |
| F3 | LoRA checkpoint hash equals TRAINING\_RECORD.md |
| F4 | Training-isolation report clean (exact, near-duplicate, document level) |
| F5 | Tau selected on calibration for the final config, THRESHOLD.json hashed; same for every S config |
| F6 | ITERATION\_LOG.md complete, at most 3 cycles, baselines' log complete with equal budget |
| F7 | Pre-registration hashes unchanged since Week 4 |
| F8 | Lockfiles and container image digests recorded |
| F9 | Pinned model snapshots confirmed available (not scheduled for deprecation before Week 13) |

**Seal steps**

| Step | Action | Acceptance |
| --- | --- | --- |
| 9.1 | Build `SEAL_MANIFEST.json`: SHA-256 of config.yaml, every prompt, LoRA adapter weights, retriever config and index hash, THRESHOLD.json, all taus, harness commit, both repo commits, lockfiles, container digests, snapshot IDs, split file hashes, run-order seed | Every file listed |
| 9.2 | `v1_config_hash` = SHA-256 of the canonical manifest | Recorded |
| 9.3 | Tag both repos in lockstep `kouka-v1-frozen-<date>`, GPG-signed; artifacts stored in the object-locked store | Signatures verify |
| 9.4 | Copy the frozen config to `reliability-core/checkpoints/v1/frozen_config.yaml` (in kouka-private, immutable) | Committed |
| 9.5 | Write FROZEN.md: date, config hash, cycle count, public\_dev metrics, accepted limitations, exceptions | Committed |
| 9.6 | Externally timestamp the manifest hash: public remote push plus OpenTimestamps. Confirmation can take hours, so it is verified at pre-flight | The runner will not start without it |
| 9.7 | private\_gold stays encrypted; the key is released to the runner only after `verify_seal.py` passes | Tampered-file test refuses to run |

## 10. Weeks 9-12: package, audit, certification, release

### Week 9: reproduction package and auditor engagement (requires GO)

Owner: founder plus tech lead. A REVIEW outcome needs the founder's recorded decision first. No audit fee is paid and no external claim is made on anything but GO.

| Step | Action | Acceptance |
| --- | --- | --- |
| 10.1 | Assemble `scorecard/repro/`: METHODOLOGY.md, INSTRUCTIONS.md, PREREGISTRATION.md with timestamp proofs, harness, public\_dev.jsonl, schema.json, corpus\_manifest.json plus fetch script, per-item public\_dev baseline outputs, private\_gold **aggregates only** (no items, no per-item outputs), scorecard.md and pdf labeled UNAUDITED, FROZEN.md, VALIDATION.md, LICENSE | All files present; denylist scan finds no private content |
| 10.2 | Test INSTRUCTIONS.md: fresh clone, API keys, corpus, then reproduce the public\_dev scorecard in under one day | Matches within the run-to-run band measured from the 4 runs |
| 10.3 | Build the NDA package: private\_gold, calibration, prompts, config, finetune, THRESHOLD.json, TRAINING\_RECORD.md, SEAL\_MANIFEST.json, encrypted raw-response archive, judge configs, ZDR terms | Complete, no gaps |
| 10.4 | Convert the Weeks 5-7 scoping retainer into a full engagement with the primary auditor; keep a second auditor warm. Fee is never contingent on the outcome. Brief: what Kouka is, certification scope below, 3-4 week timeline, fee range $15K-$40K | Signed engagement |
| 10.5 | NDA reviewed by counsel: scope-limitation clause in the auditor's own words (not an endorsement of model quality). Auditors rarely issue reliance letters for named investors, so counsel decides whether to request one; the investor release never depends on it | NDA signed |
| 10.6 | Deliver the package | Auditor confirms receipt; reproduction begins |

**Certification scope (the four items)**

1. **Dataset integrity:** gold-set construction, cross-annotation agreement, split sizes and disjointness.
2. **Process integrity:** pre-registration predates every baseline call; freeze, seal and external timestamps; one sealed run.
3. **Training-data isolation:** zero overlap by exact, near-duplicate and document-level checks.
4. **Reproduction:** independent reproduction of the public\_dev scorecard, and independent re-scoring of archived private\_gold outputs matching the sealed results. Programmatic metrics must match exactly; judge-scored metrics within the judge's run-to-run band recorded in RUN\_RECORD.md.

### Weeks 10-12: parallel work

| Week | Auditor | Kouka |
| --- | --- | --- |
| 10 | Reproduce public\_dev; verify pre-registration hashes and both external timestamps; verify RUN\_SEAL | Phase 2 public release after the auditor confirms public reproduction; design-partner meetings |
| 11 | Re-score private\_gold from archived outputs; verify training isolation by hash and by re-running the near-duplicate check | MOUs in negotiation; pilot pricing finalized |
| 12 | Draft certification letter, sent to Kouka for factual-accuracy review (not approval); issue the final letter | Confirm Rule 1 evidence status; draft Sprint 1 term sheets |

**Hard rule:** no post-freeze change to reliability-core, prompts, threshold, baselines or training. A defect found now is a Sprint 1 finding. It is investigated on the regression split, never on private\_gold, and engineering sees private\_gold aggregates only.

### Releases (RELEASE\_PLAN.md)

| Phase | When | Content |
| --- | --- | --- |
| 0 | Week 9 | Auditor delivery |
| 1 | Weeks 9-10, GO only | Private release to active investors; every number labeled UNAUDITED: sealed internal run, audit in progress. The Sprint 1 raise starts here |
| 2 | Weeks 10-11 | Public reproduction package and public\_dev results; private\_gold aggregates labeled UNAUDITED |
| 3 | Week 12-13 | Certification release after the signed letter |

### Design-partner pipeline (founder, Weeks 6-12)

No result claims to partners before GO. `partners/DESIGN_PARTNER_PIPELINE.md` targets 15 identified and at least 8 qualified financial-services partners (bank, broker-dealer, asset manager, insurer; SR 11-7 context; ACV range $25K-$500K). Qualified means a named champion, an identified budget owner and a held discovery call. Columns: partner, vertical, stage (Identified, Qualified, Evaluation, Pilot MOU), champion, budget owner, next step, est. ACV, stage probability, MOU status.

Weighted pipeline = sum of (est. ACV x stage probability) for partners at Evaluation or later. It is reported weekly but, under the D1 default, is non-binding: 8-10 partners cannot reach a $6M-$10M weighted figure. Pilot one-pager has three tiers: Evaluation (free), Pilot ($25K-$100K with an MOU stating the conversion price), Production ($100K-$500K per year). `partners/RULE_1_EVIDENCE.md` is updated weekly from Week 10.

### Week 12: certification and close-out

| Step | Action | Acceptance |
| --- | --- | --- |
| 10.7 | Receive the signed certification letter (four-item scope) | Letter in hand |
| 10.8 | Check certified numbers against the sealed scorecard. A material discrepancy is treated as NO-GO and escalated to the founder | Check documented |
| 10.9 | Append certification to the scorecard (public and private versions); remove UNAUDITED labels only from certified items | Phase 3 release ready |
| 10.10 | Record Rule 1 evidence status per D1 | `partners/RULE_1_EVIDENCE.md` current |
| 10.11 | Sprint 0 close-out | Sealed scorecard, certified audit, public reproduction package, documented pipeline |

**Sprint 0 definition of done:** pre-registered and sealed scorecard generated by script; GO recorded; signed independent certification letter; public reproduction package; at least 8 qualified partners. If the auditor slips, the letter lands in Week 13-14 and the UNAUDITED labels stay until it does.

Kill criterion check: it fired at Week 8 under Section 3.7. Re-confirm at close-out that the certified results still satisfy it. Do not raise on an artifact that fails it.

## 11. Sprint 1: validation and first revenue

Timing: months in Sprints 1-4 count from T0, the GO decision (Sprint 0 Week 8 Day 5). Sprint 1 spans T0 to T+6. Revenue and customer milestones are targets, not guarantees; engineering gates are within Kouka's control, revenue gates are not. Valuation consequences live only in /PLAN.md.

Goal: move from a certified result to externally deployed paid pilots. Definition of done: 3-5 paid pilots converted from design partners; 2-3 named case studies with measured error profiles; $100K-$500K pilot revenue; production-ready API and integration layer.

Ground rules: production work happens in a new repo `kouka-service`. The frozen reliability core is vendored by hash and never edited in place. Added staffing: SRE 0.5 FTE from Sprint 1 Week 3 (v1 started SRE in Sprint 2 although Sprint 1 requires multi-AZ, chaos and load tests), solutions engineer 1.0, designer 0.25. Customer data is never used for training unless a customer consents in writing, in which case it goes into a separate model version that requires its own certification. Customer Q&A pairs never enter any benchmark split.

### Workstream 0 (new): regression split

Weeks 1-3. An expert authors 60 answerable and 20 unanswerable items from eval\_eligible documents, same schema, same validation gates, disjoint from every other split. Acceptance: CI regression job configured in Week 4.

### Workstream A: production hardening (Weeks 1-8)

Owner: tech lead, second engineer, SRE.

| Week | Step | Acceptance |
| --- | --- | --- |
| 1-2 | Extract the reliability core into a FastAPI service: `/answer`, schemas, request tracing, Docker | Smoke test via curl; parity test: 20 public\_dev items match the Sprint 0 pipeline output at the same seeds |
| 2-3 | Serve Qwen 3 32B plus LoRA with vLLM: batching, warm pool. No token streaming of unverified text: the answer is delivered after verify, decide, abstain. Offer an async mode. Streaming applies only to the final verified answer | p95 measured on the full path including verify and re-prompt |
| 3 | Set the SLO from that measurement. If measured p95 is at most 1.3s, SLO is p95 under 2s. Otherwise SLO = measured p95 x 1.3, with async mode offered | SLO documented from data |
| 3-4 | Retrieval service with a separate index per customer corpus, incremental indexing, tenant isolation | Two tenant indices verified non-overlapping |
| 4-5 | Verifier as a separate service with retry and fallback. Fail closed: if the verifier is down, return an abstain with reason `verifier_unavailable`, never an unverified answer | Verifier outage drops no request and ships no unverified claim |
| 5-6 | Observability: OpenTelemetry traces, latency histograms, error rates, cost per request | Dashboard shows p50/p95, error rate, cost/1K |
| 6-7 | Rate limiting, API-key auth, quotas | Load test: 100 concurrent requests, no failure |
| 7-8 | HA: multi-AZ, health checks, graceful shutdown | Chaos test: kill one instance, no dropped request |

Gate: staging answers authenticated requests with schema-valid output, p95 within the documented SLO, trace exportable, parity test green.

### Workstream B: customer integration layer (Weeks 1-12, resequenced)

Owner: solutions engineer plus designer. v1 put the per-customer report tooling in Weeks 5-6, after the Month 2 Evaluation tier needed it.

| Week | Step | Acceptance |
| --- | --- | --- |
| 1-3 | Corpus ingestion: PDF/HTML/DOCX parser, chunking, indexing via CLI or upload (admin UI comes later) | A 500-document corpus ingests in under 30 min |
| 2-4 | Per-customer evaluation harness: the customer supplies 20-50 Q&A pairs; Kouka produces a reliability report | Report PDF generated end to end on a synthetic customer corpus |
| 4-6 | Integration patterns: REST, SDKs (Python and TypeScript), document upload and batch mode | SDK example runs against staging |
| 5-8 | Pilot dashboard (usage, cost, abstention rate, top error categories, sample failures) and admin upload UI | Customer sees only their own metrics |
| 8-12 | Pilot support: Slack channel, weekly error review, custom metrics | Pilot SLAs met |

Gate: the first pilot customer ingests their corpus and runs their own evaluation within 2 weeks of kickoff.

### Workstream C: compliance and documentation (Weeks 4-12)

| Week | Step | Acceptance |
| --- | --- | --- |
| 4-5 | SR 11-7-aligned model documentation template: description, validation methodology, limitations, monitoring plan | Reviewed by one compliance advisor |
| 5-6 | Per-customer reliability report: certified benchmark, customer-eval results, error analysis, monitoring plan | Template populated from a real pilot |
| 6-8 | Data handling: encryption at rest and in transit, PII redaction in logs, retention policy, DPA template | Security questionnaire answerable |
| 8-10 | SOC 2 readiness gap assessment covering both Type I and Type II | Gap report and Sprint 2 remediation plan |
| 10-12 | Audit support: log retention, model version tracking, change management | Ready for a customer's internal audit |

Gate: one pilot customer's compliance team accepts the reliability report and security documentation.

### Workstream D: multi-domain groundwork (research, Weeks 8-16, 0.25 FTE)

| Week | Step | Acceptance |
| --- | --- | --- |
| 8-10 | Domain #2 corpus (legal or healthcare compliance, chosen by pilot demand); doc\_roles assigned at freeze | Corpus frozen, doc\_ids assigned |
| 10-12 | Gold set of 150-250 items, same schema and gates | Cross-annotation passes at the same thresholds |
| 12-16 | Run the reliability core on domain #2 without retraining | Generalization gap quantified; a negative result is a valid finding |

### Sprint 1 sales milestones (founder-owned, engineering-supported)

| Month | Milestone | Engineering support |
| --- | --- | --- |
| 2 | 3 design partners signed for the free Evaluation tier | Onboarding, corpus ingestion |
| 2-3 | First Evaluation completed with a reliability report | Report generation, error analysis |
| 3-4 | 2 partners convert to paid Pilot ($25K-$100K) with a signed MOU stating the conversion price | Pilot dashboard, weekly reviews |
| 4-5 | 3rd pilot signed; 2 case studies drafted with customer approval | Case-study data extraction |
| 5-6 | $100K-$500K pilot revenue recognized | ARR tracking, revenue reporting |

### Sprint 1 quality gates (end of Month 6)

1. Certified result deployed in production for at least 2 customers.
2. Paid pilot revenue of $100K-$500K recognized.
3. 2-3 named case studies approved, with measured error profiles.
4. Rule 1 status recorded in RULE\_1\_EVIDENCE.md per D1; consequences per /PLAN.md.
5. Production SLO met over the trailing 30 days: the SLO documented in Workstream A, and 99.5% availability.
6. At least 1 customer's compliance team has accepted the reliability report.
7. Multi-domain report: generalization gap quantified.
8. DPA, encryption and PII redaction in place; SOC 2 gap report ready.

## 12. Sprint 2: repeatable revenue (T+6 to T+12)

Goal: convert pilots to repeatable paid contracts and show retention and unit economics. Definition of done (targets): $3M-$5M ARR; gross margin at least 70%; LTV/CAC above 3x; NRR above 100%; multi-tenant platform with billing and a self-serve tier. Valuation consequences live only in /PLAN.md.

### Workstream A: multi-tenant platform (Months 6-12)

Owner: tech lead, second engineer, SRE.

| Month | Step | Acceptance |
| --- | --- | --- |
| 6-7 | Tenant isolation: per-tenant retrieval index, model config where needed, quota, audit log | Two tenants verified isolated at storage, compute and logging |
| 7-8 | Billing: usage metering (tokens, requests, documents), Stripe, invoices, dunning | End to end: signup, use, invoice, payment |
| 8-9 | Self-serve onboarding: signup, API keys, quickstart, rate-limited sandbox tier | Signup to first successful API call in under 10 min |
| 9-10 | Admin console: tenant management, usage dashboards, support tools, feature flags | Support resolves a customer issue without engineering |
| 10-12 | Enterprise: SSO (SAML/OIDC), RBAC, audit-log export, VPC peering option, on-prem option | First enterprise customer onboarded via SSO |

Gate: one self-serve and one enterprise tenant run simultaneously with isolated data and correct billing.

### Workstream B: reliability core v2 and the evaluation pipeline (Months 6-10)

Owner: tech lead.

| Month | Step | Acceptance |
| --- | --- | --- |
| 6-7 | Cross-model verifier replacing self-verification (for example Claude or a larger open model) | Delta vs v1 on faithfulness, citation precision, cost, measured on the dev pool |
| 7-8 | Cross-encoder reranker | Measured on the dev pool; integrate only if the paired test shows a significant gain, otherwise document and keep v1 retrieval |
| 8-9 | Domain #2 production decision from the Sprint 1 generalization report | Decision documented: productionize, retrain or reject |
| 8-10 | Author `private_gold_v2` (at least 300 answerable and 60 unanswerable, fresh items, same gates) for v2 certification | Gold gates G1-G8 pass |
| 9-10 | CI regression suite on every model or config change | See below |

**Dev pool:** public\_dev plus regression (200 items: 160 answerable, 40 unanswerable). CI runs on the dev pool only, never on private\_gold. A change is blocked when a one-sided paired bootstrap (5,000 resamples, alpha 0.05) shows significant degradation on any tracked metric. A point drop above 2 points raises a non-blocking alert, because v1's blocking 2-point threshold sits inside the noise at this sample size.

**v2 certification:** run the Section 8-9 protocol again on private\_gold\_v2 (pre-registration, freeze, seal, one sealed run, auditor). After the v1 certification letter is issued, the v1 private\_gold is retired and may join the dev pool.

Gate: v2 certified on private\_gold\_v2 with the same four-item scope, delta vs v1 reported, CI gate active.

### Workstream C: SOC 2 (Months 8-12)

Owner: SRE plus founder.

| Month | Step | Acceptance |
| --- | --- | --- |
| 8 | Choose auditor; scoping call; remediate the Sprint 1 gap report | Auditor engaged, remediation plan committed |
| 9-10 | Implement controls: access, change management, incident response, vendor management, monitoring; **SOC 2 Type I report issued** (financial-services buyers ask early) | Type I report in hand |
| 10-11 | Open the Type II observation window (plan 6 months; the auditor sets the minimum) | Observation begun with controls operating |

v1 expected the Type II report around Months 12-14, which is infeasible: observation alone needs 3-6 or more months. The Type II report is now planned for Months 16-18 (Sprint 3).

### Workstream D: API and developer experience (Months 7-11)

| Month | Step | Acceptance |
| --- | --- | --- |
| 7-8 | API v1 stable: versioning, deprecation policy, changelog | Breaking changes require v2 |
| 8-9 | SDK GA: Python and TypeScript with tests, retries, streaming of verified answers | Published to PyPI and npm |
| 9-10 | Docs site: quickstart, API reference, integration guides, methodology | Search works |
| 10-11 | Webhooks: answer-complete, eval-complete, error events | Reliable delivery with retries |

Gate: an external developer integrates Kouka without talking to Kouka.

### Sprint 2 milestones and quality gates

| Month | Milestone |
| --- | --- |
| 6-7 | 2 pilots converted to annual contracts ($100K-$500K each); first case study published |
| 7-8 | $1M ARR; 10+ paying customers |
| 8-9 | Self-serve tier live; gross margin tracked at 65%+ |
| 9-10 | $2M-$3M ARR; NRR above 100% |
| 10-11 | First multi-year enterprise contract |
| 11-12 | $3M-$5M ARR; gross margin at least 70%; LTV/CAC at least 3x |

`finance/RULE_2_EVIDENCE.md` is updated monthly: ARR, MoM growth, gross margin, LTV/CAC, NRR. End-of-Month-12 gates:

1. ARR $3M-$5M recognized.
2. Gross margin at least 70%.
3. LTV/CAC at least 3x.
4. NRR above 100%.
5. Rule 2 evidence recorded; consequences per /PLAN.md.
6. 2+ enterprise tenants live with isolated data.
7. v2 certified with delta vs v1 reported.
8. SOC 2 Type I issued; Type II observation underway.
9. Self-serve tier live with at least 10 paying accounts.

## 13. Sprint 3: scale (T+12 to T+24)

Goal (targets): $10M-$15M ARR; category-default evidence in the first vertical; multi-domain proven. Definition of done: SOC 2 Type II complete; 2+ verticals in production; NRR above 110%; audited reliability at scale.

### Workstream A: scale infrastructure (Months 12-18)

| Month | Step | Acceptance |
| --- | --- | --- |
| 12-13 | Capacity planning and cost-reduction levers | Target under 50% of Sprint 2 cost/1K at 10x volume |
| 13-14 | Quantization (GPTQ/AWQ), speculative decoding, KV-cache work. Every such config is a new model version: it runs the CI gate and, if sold as certified, needs re-certification | p95 unchanged, cost reduced, gate green |
| 14-15 | Multi-region (US, EU) with region-aware routing | EU customer data stays in EU |
| 15-16 | Autoscaling (request- and GPU-based), scale-to-zero for idle tenants | Cost falls at low utilization |
| 16-18 | Error budgets, incident response, post-mortems, on-call | 99.9% availability over trailing 90 days |

### Workstream B: verticals #2 and #3 (Months 12-20)

| Month | Step | Acceptance |
| --- | --- | --- |
| 12-14 | Productionize domain #2: corpus, gold set, customer pilots | 2 pilots in domain #2 |
| 14-16 | Certify domain #2 on the benchmark protocol; document delta vs domain #1 | Certification extension or separate certificate |
| 16-18 | Domain #3 selection and research | Corpus, gold set, generalization report |
| 18-20 | Productionize domain #3 if the gap is acceptable | 1 pilot in domain #3 |

### Workstream C: enterprise and compliance (Months 12-20, resequenced)

| Month | Step | Acceptance |
| --- | --- | --- |
| 12-14 | HIPAA readiness if healthcare: BAA template, PHI handling, encryption | Ready for first HIPAA customer |
| 14-16 | ISO 27001 readiness if EU demand | Readiness report |
| 16-18 | **SOC 2 Type II report received** | Report in hand, shared with prospects |
| 18-20 | FedRAMP readiness assessment if federal demand | Gap report; Sprint 4 decision |

### Workstream D: platform API and ecosystem (Months 14-22)

| Month | Step | Acceptance |
| --- | --- | --- |
| 14-16 | Evaluation-as-a-Service API | 5+ external users |
| 16-18 | Certification program for third-party models. Kouka would certify models it competes with, so use a separate sealed split per certification, an independent audit of the program, and disclosed conflicts | First external model certified |
| 18-20 | Partner integrations: Snowflake, Databricks, Palantir, Bloomberg (domain-dependent) | 2+ integrations live |
| 20-22 | Public eval leaderboard and community submissions | 10+ submissions |

Do not include Evaluation-as-a-Service or certification in ARR projections until the first paid external customer.

### Sprint 3 milestones and quality gates

| Month | Milestone |
| --- | --- |
| 12-14 | $5M-$7M ARR; first multi-year enterprise contract renewed |
| 14-16 | $7M-$9M ARR; NRR above 110%; first paying customer in domain #2 |
| 16-18 | $9M-$11M ARR; 2+ verticals in production |
| 18-20 | $11M-$13M ARR; first Eval-as-a-Service revenue |
| 20-22 | $13M-$15M ARR; category-default evidence in vertical #1 |
| 22-24 | $15M+ ARR; audited reliability at scale; multi-year contracts at least 30% of ARR |

`strategy/CATEGORY_DEFAULT_EVIDENCE.md` holds four items, each backed by a customer or third-party artifact: NRR above 120%, ecosystem adoption, independent audits at scale, multi-domain production. End-of-Month-24 gates:

1. ARR $10M-$15M recognized.
2. NRR above 110%.
3. Multi-year contracts at least 30% of ARR.
4. SOC 2 Type II complete.
5. 2+ verticals in production with paying customers.
6. Third-party audit of production reliability (uptime, accuracy on customer evals, error profiles) over the trailing 6 months.
7. At least 3 of the 4 category-default items evidenced.
8. Eval-as-a-Service with at least 5 external users and 1 paid external customer.

Consequences of the evidence status live in /PLAN.md.

## 14. Sprint 4: category standard (conditional, Month 24+)

Not a planned sprint: an outcome earned by evidence. Entry criteria: all Sprint 3 gates met, plus at least 3 of 4 category-default items.

- **Standards engagement:** contribute Kouka's reliability metric to a standards body (NIST AI RMF, an ISO 42001 working group, or a financial-services consortium) so it can become the reference metric.
- **Certification as a product:** certify third-party models at scale as a revenue line, under the independence safeguards in Section 13.
- **Platform ecosystem:** a marketplace of certified models, eval suites and domain corpora.
- **International:** EU and APAC regions with local compliance.

Exit evidence: $25M+ ARR, NRR above 120%, ecosystem lock-in (certification revenue or marketplace), independent audits at scale, and evidence that Kouka is the default reliability layer. Consequences per /PLAN.md.

## 15. Cross-sprint engineering standards

**Evaluation hygiene (new)**

| Set | Who may use it | For what |
| --- | --- | --- |
| public\_dev | Anyone | Iteration, error analysis, baseline tuning, reproduction |
| calibration | Tech lead | Tau selection only |
| regression plus public\_dev (dev pool) | Engineering | CI gate, Sprint 1+ iteration |
| private\_gold (per major version) | Runner in final mode only; auditor | Certification only. Per-item outputs are auditor-only; engineering sees aggregates. Refreshed for every certified major version |

Pin dated model snapshots, never aliases. Archive every raw response with its hash. Provider and judge calls on private data require written ZDR terms.

**Code quality:** unit tests on all production code (at least 80% coverage on the reliability core); integration tests for every API endpoint; CI with lint, type-check, unit, integration and, from Sprint 2, the regression gate; every PR reviewed by one other engineer; ADRs for any change to the reliability core, retrieval or verifier.

**Security:** secrets in a vault, never in code or env files; dependency scanning in CI; annual penetration test and a rehearsed incident-response plan from Sprint 2.

**Data handling:** AES-256 at rest, TLS 1.3 in transit; PII redaction in all logs; per-contract retention; DPA template for all customers; no training on customer data by default.

**Model lifecycle:** every production model version tagged, hashed and recorded in MODEL\_REGISTRY.md; every change runs the regression gate; rollback plan for every model change.

**Observability:** every request traced (OpenTelemetry); dashboards for latency, error rate, abstention rate, cost per request, per-tenant usage; alerts on p95 breach, error rate above 1%, cost anomaly, model regression.

**Documentation:** auto-generated OpenAPI reference; integration guides per customer type; versioned public methodology; redacted public post-mortems for customer-facing incidents.

## 16. Limitations printed on every scorecard

1. Verifier self-verification bias (generator and verifier share a model in v1; S shares it too).
2. One domain and one corpus; no generalization claim until the Sprint 1 report.
3. Judge-scored metrics carry judge error; any metric with kappa below 0.60 is flagged low-confidence.
4. Abstention TPR uses 60 unanswerable items: about plus or minus 10 points at 95%.
5. Gold items were drafted with LLM assistance and human-verified (disclosed per item).
6. Frontier comparators are the strongest at the pre-registration date; newer models are not covered.
7. ZDR is contractual trust. Items reach providers during the sealed run, so private\_gold is refreshed per major version.
8. Provider models drift or deprecate; the archived raw outputs are what the auditor re-scores.
9. Tau is calibrated on 100 items and reported with a bootstrap CI.

## 17. What this plan does not do, and the handoff checklist

It does not guarantee revenue, set pricing (founder-owned; engineering supports metering and billing), cover legal entity structure, fundraising or investor relations, or contain valuation assumptions (see /PLAN.md).

Before handing this document to the dev team, confirm:

- [ ] /PLAN.md has Rules 1 and 2, with D1 resolved or its default recorded.
- [ ] Decisions D1-D6 answered or defaults recorded as ADRs.
- [ ] Cash-budget quotes in; GPUs reserved for Weeks 5-8.
- [ ] Experts A and B contracted for Weeks 2-3 with rubric and worked examples; the LLM drafting model chosen outside the benchmarked families.
- [ ] Corpus sources licensed with counsel sign-off.
- [ ] Written ZDR and no-training terms for every provider and judge.
- [ ] Auditor shortlist of 6-8 named individuals by Week 5 Day 1; scoping retainer by Week 7.
- [ ] Second-engineer hiring started in Week 1, with a contractor fallback identified.
- [ ] Acquisition status resolved or mitigated: the experts carry Weeks 2-3 regardless, and the second engineer is a Week 4 hire at the latest.

The one thing the dev team must internalize: everything downstream rests on one pre-registered, sealed, independently certified scorecard. Three gates are where plans like this die: the gold set (Weeks 2-3), training-data isolation (Week 5), and one-shot discipline plus the Go/No-Go (Weeks 7-8). Protect all three.
