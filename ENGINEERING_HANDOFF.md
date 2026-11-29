Kouka Engineering Handoff — Sprint 0 through Revenue (v2, corrected)

Audience: Dev team lead and engineers. Companion documents: /PLAN.md (governance), METHODOLOGY.md (metric definitions), PREREGISTRATION.md (Week 3 predictions).

What this document is: the execution spec. Every sprint has a goal, a week-by-week breakdown, technical specifications precise enough to implement, acceptance criteria, and deliverables. If a step is ambiguous, the ambiguity is a bug in this document — flag it, don't improvise.

What this document is not: the valuation ladder (see /PLAN.md), the governance rules (see /PLAN.md §Rule 1, §Rule 2), or the strategic rationale (see prior planning docs). Engineers build artifacts; artifacts price.

---

Changelog (v1 → v2)

Critical fixes:

· C1 Week 1 builds a minimal harness/runner.py (smoke-test path); Week 3 extends it to the full run matrix. Prior version had an unsatisfiable dependency.
· C2 Week 2 now schedules the 35 calibration items (20 answerable, 15 unanswerable) with a 10-item spot-check gate.
· C3 Week 4 specifies the LoRA training-data source: held-out corpus documents → synthetic QA via teacher model → human spot-check. Prior version left training data undefined.
· C4 Week 5 timestamp ordering fixed: freeze commit pushed to public remote before the run; RUN_SEAL.json OpenTimestamps-stamped immediately after the run and before opening results.
· C5 Rule 1(b) arithmetic corrected in /PLAN.md: weighted pipeline ≥ $6M–$10M requires ~20+ partners at ≥$500K expected ACV; Rule 1(a) (one signed MOU with conversion price) is the primary path.
· C6 Kill criterion moved to Week 5 Day 5 post-run, before Phase 1 raise window.
· C7 Second-engineer hiring: search starts Week 1, offer by Week 3, start by Week 5; solo Weeks 4–5 as fallback.

Material fixes:

· M1 Dry-run row count corrected: 80 rows (5 × 2 models × 2 conditions × 4 runs).
· M2 Baselines run on both public_dev and private_gold in Week 3.
· M3 Sprint naming clarified: "Sprint 0 raise window (Weeks 7–10)" and "Sprint 1 execution (Months 2–6, Series A period)."
· M4 Pilot-to-production conversion risk added to Sprint 1 gates (≥2 MOUs at ≥$250K conversion price by Month 5).
· M5 p95 gate unified: min(2s, 1.5× Sprint 0 p95).
· M6 SOC 2 Type II timeline flagged as risk (3-month window is at bottom of standard 3–6 month range).
· M7 Pricing decision gate added before Sprint 2 billing implementation.
· M8 Hiring timeline completed (solutions engineer, designer, SRE).
· M9 Sprint 1 budget and runway stated.
· M10 Auditor budget raised to $25K–$75K; fallback path if no auditor will sign reliance.

Scope notes incorporated as risks where relevant (S1–S10 in original review).

---

Team topology and assumptions

Role FTE Sprints Hiring timing Notes
Tech lead / engineer 1.0 0–3 Start Week 1 Owns harness, reliability core, production architecture
Domain-expert contractor 0.5 0 (Wk 2) Start Week 2 Gold-set construction; financial services
Second engineer 1.0 0 (Wk 5–10), 1–3 Search Wk 1; offer Wk 3; start Wk 5 Fallback: solo Weeks 4–5 if search slips
Solutions engineer 1.0 1–3 Offer by Week 8 (Sprint 0); start Month 2 Week 1 Pilot deployments, integration, customer-facing technical work
Infrastructure / SRE 0.5 2–3 Offer Month 5; start Month 6 Week 1 Multi-tenant, billing, SLA
Designer 0.25 1–2 Contract Month 2 Week 1 API console, pilot dashboards

Assumption: Sprint 0 starts with 1.0 engineer + 0.5 domain expert. Second engineer joins by Week 5. If the pending acquisition is unresolved at Week 1, the domain expert carries Week 2 and the second engineer hiring is prioritized — do not let Week 2 slip.

Hiring risk (C7): Senior ML/infra hiring typically takes 6–8 weeks. The search must begin Week 1 (not Week 3). If no offer by Week 3, plan for solo execution Weeks 4–5 and shift the second engineer's first deliverable to Week 6.

---

SPRINT 0 — Evidence Engine (Weeks 1–10)

Goal: Produce the certified scorecard that reprices Kouka from $0–$5M to $10M–$20M.

Definition of done: Signed certification letter from independent auditor; sealed scorecard; reproduction package public; design-partner pipeline with 8+ qualified.

---

Week 1 — Scaffold and decisions

Owner: Engineer. Duration: 5 days.

Day 1–2: Repo and governance

Step Action Acceptance
1.1 git init; create directory structure per §Repo structure Repo clones; make setup runs clean
1.2 Write PLAN.md verbatim: ladder, Rule 1 (with corrected $6M–$10M pipeline arithmetic per C5), Rule 2, open-source split Rules are binding text, not paraphrase
1.3 Write .gitignore: evalset/private_gold.jsonl, evalset/calibration.jsonl, reliability-core/prompts/, reliability-core/config.yaml, reliability-core/finetune/, evalset/corpus/ git status shows no private files
1.4 pyproject.toml with dependencies: pydantic, ragas, factscore, vllm, transformers, peft, rank_bm25, sentence-transformers, openai, anthropic, pytest pip install -e . succeeds

Repo structure:

```
kouka/
├── PLAN.md
├── README.md
├── Makefile
├── pyproject.toml
├── harness/
│   ├── runner.py               # extended in Week 3
│   ├── parse.py
│   ├── scoring.py
│   ├── report.py
│   ├── adapters/{base,openai_gpt5,anthropic_claude,local_qwen}.py
│   ├── metrics/{faithfulness,factscore,citation,abstention,cost,latency}.py
│   └── prompts/{system.md,c1_user.md,c2_user.md}
├── evalset/
│   ├── schema.json
│   ├── public_dev.jsonl
│   ├── private_gold.jsonl      # gitignored
│   ├── calibration.jsonl       # gitignored
│   ├── anchor_map.json
│   ├── corpus_manifest.json
│   ├── corpus/                 # gitignored
│   └── VALIDATION.md
├── reliability-core/           # private subpaths gitignored
│   ├── prompts/{generate,verify}.md
│   ├── schemas/{answer,abstain}.json
│   ├── retrieval.py
│   ├── verifier.py
│   ├── abstention.py
│   ├── pipeline.py
│   ├── config.yaml
│   └── finetune/{lora_config.yaml,train.py,TRAINING_RECORD.md}
├── calibration/
│   └── THRESHOLD.json
├── baselines/
│   └── results/
├── scorecard/
│   ├── scorecard.md
│   ├── scorecard.pdf
│   ├── PREREGISTRATION.md
│   └── repro/{METHODOLOGY.md,INSTRUCTIONS.md}
├── partners/
│   ├── AUDIT_NDA.md
│   ├── DESIGN_PARTNER_PIPELINE.md
│   └── RELEASE_PLAN.md
├── scripts/{build_public_dev.py,run_baselines.sh,run_kouka.sh,build_scorecard.sh}
└── tests/
```

Day 3: Schema and metric definitions

Step Action Acceptance
1.5 Write evalset/schema.json per Week 2 §2 JSON Schema validates a hand-authored sample item
1.6 Write harness/metrics/*.py docstrings with the exact definitions from Week 3 §2 Docstrings match METHODOLOGY.md verbatim
1.7 Write harness/adapters/base.py: ModelAdapter.generate(question, passages) -> ModelResponse Interface defined; no implementation
1.8 Write evalset/VALIDATION.md template: agreement table, rejection log, kappa placeholder Template committed

Day 4–5: End-to-end smoke test (C1 fix)

Step Action Acceptance
1.9 Implement harness/adapters/openai_gpt5.py Returns schema-valid ModelResponse
1.10 Write 3 hand-authored eval items (1 easy, 1 medium, 1 hard) in evalset/public_dev.jsonl as placeholders Schema-valid
1.11 Implement minimal harness/runner.py: load items → call one adapter → write scores.json. This is the smoke-test path; Week 3 step 3.5 extends it to the full matrix python -m harness.runner --evalset=public_dev --models=gpt5 --condition=c1 produces baselines/results/gpt5/scores.json on 3 items
1.12 Write README.md: what Kouka is, how to run, what's private Onboarding doc exists

Week 1 gate: One question flows end-to-end through harness → adapter → scoring → scores.json. If this does not work by Day 5, do not start Week 2.

Risk: Week 1 slips if the engineer tries to build all adapters or the full runner before the smoke test. The smoke test needs one adapter, three items, and a minimal runner. Week 3 extends the runner; it does not create it.

---

Week 2 — Gold-set construction (bottleneck week)

Owner: Domain expert (contractor). Support: Engineer (corpus ingestion, doc_id assignment, validation script only). Duration: 5 days.

Full spec: Week 2 Guide (delivered). Dev-team execution summary with C2 fix (calibration items scheduled):

Day Domain expert Engineer Gate
Mon Read rubric + worked examples; orient on corpus Freeze corpus (corpus_version: "2026-W2"); assign doc_ids; build anchor_map.json; write scripts/validate_evalset.py Corpus manifest + anchor map committed
Tue Draft 120 answerable items (tier-stratified) validate_evalset.py checks: schema, required ⊆ acceptable, citation resolves to corpus First batch validates
Wed Draft 120 more answerable + 25 unanswerable + 35 calibration items (20 answerable, 15 unanswerable) Run validation; return errors Second batch + calibration validates
Thu Draft remaining + 20 unanswerable; self-review + 10-item calibration spot-check with second expert Select 50-item inter-annotator sample (stratified: 35 answerable across tiers, 15 unanswerable) Full draft set + calibration validated
Fri Inter-annotator review with second expert; resolve disagreements Compute agreement metrics; scripts/build_public_dev.py with fixed seed; finalize splits VALIDATION.md complete

Quality gates (non-compressible):

1. 300–500 answerable + 30–50 unanswerable.
2. 100% schema-valid; required ⊆ acceptable for every item.
3. Difficulty distribution within ±10 points of 20/50/30.
4. Inter-annotator: answer equivalence ≥85%, citation agreement ≥80%, answerability agreement ≥90%, κ ≥0.75.
5. Rejection rate ≤15%, all logged.
6. Every required_citation resolves to a real doc_id#section.
7. public_dev.jsonl (100 items) stratified; no unanswerable items in public_dev; seed recorded.
8. Calibration set (C2): calibration.jsonl (35 items) validates against schema; 10-item spot-check by second expert confirms answerability calls.

What the engineer must NOT do in Week 2: write gold items. The engineer validates; the domain expert authors. If the domain expert is unavailable, Week 2 slips — do not let the engineer fill in.

Risk: Thursday draft falls short → schedule slips one day, not the inter-annotator check. A late gold set is recoverable; a bad one invalidates the scorecard.

---

Week 3 — Baseline incumbents

Owner: Engineer (+ second engineer if onboarded by Week 3). Duration: 5 days.

Full spec: Week 3 Guide (delivered). Execution summary with M1, M2 fixes:

Day 1: Pre-registration (must complete before any baseline call)

Step Action Acceptance
3.1 Write scorecard/PREREGISTRATION.md per Week 3 §7 Contains: conditions, prompt hashes, sampling policy, judge model, metric definitions, predictions P1–P4
3.2 Write harness/prompts/{system,c1_user,c2_user}.md; compute SHA-256 of each Hashes recorded in PREREGISTRATION.md
3.3 Implement harness/parse.py: fence-strip, json.loads, one repair pass, parse_status field Unit tests pass on 10 fixtures (valid, fenced, malformed, empty)
3.4 Implement harness/adapters/anthropic_claude.py Both adapters return schema-valid ModelResponse

Gate: PREREGISTRATION.md is committed with hashes. No baseline calls until this commit exists.

Day 2–3: Baseline runs

Step Action Acceptance
3.5 Extend harness/runner.py to full matrix: condition loop (C1/C2), model loop, run_index loop (1×temp0 + 3×temp0.7), interleaved ordering Dry-run on 5 items produces 5 × 2 models × 2 conditions × 4 runs = 80 rows (M1 fix: was 120 in v1)
3.6 Implement harness/metrics/cost.py and latency.py with price-table + hardware accounting Reports cost/1K and p95 for the dry-run
3.7 Implement harness/metrics/citation.py: precision, recall, mapping Unit tests against 5 hand-scored items
3.8 Run GPT-5 baselines on both public_dev (100) and private_gold (430) × 2 conditions × 4 runs = 4,240 calls (M2 fix: public scorecard needs baseline comparison on public_dev) baselines/results/gpt5/ complete; no parse failures unlogged
3.9 Run Claude baselines: same matrix baselines/results/claude/ complete

Budget check: $200–$500 per model (was $150–$400 in v1 due to public_dev addition). If a run exceeds $600, stop and investigate.

Day 4–5: Judge-scored metrics

Step Action Acceptance
3.10 Implement harness/metrics/faithfulness.py (RAGAS) and factscore.py with pinned splitter version Deterministic on a 10-item fixture
3.11 Implement judge protocol: fixed primary judge (never the model being judged), judge-prompt hash recorded judge_model and judge_prompt_hash in every scored row
3.12 Run judges on all baseline outputs (both splits) Scored results in baselines/results/*/scores.json
3.13 Inter-judge agreement: 50-item stratified subsample × second judge Cohen's κ per metric reported; κ ≥0.60 or metric flagged low-confidence
3.14 Write baselines/RUN_RECORD.md: price table (with effective date), model versions, prompt hashes, judge config Auditor can reproduce from this file

Week 3 gate: All baseline calls complete (~8,480 total, up from 6,880 due to public_dev addition); scores.json populated for both models, both conditions, both splits; inter-judge κ reported; pre-registration predictions scored (hit/miss/unknown).

Risk: A provider incident corrupts a batch → re-run only the affected batch, log the retry. Do not re-run the whole matrix.

---

Week 4 — Reliability core v1

Owner: Engineer + second engineer (or solo with adjusted timeline if hiring slips). Duration: 5 days.

Full spec: Week 4 Guide (delivered). Execution summary with C3 fix (training data source):

Day 1: Retrieval (shared with baselines)

Step Action Acceptance
4.1 Implement reliability-core/retrieval.py: hybrid BM25 + dense, RRF weights 0.4/0.6, top-k=8, chunk 512/overlap 64, pinned embedding model retriever_config_hash computed and recorded
4.2 Verify retriever config hash matches the baseline C2 config exactly If mismatch, either fix the baseline or record the confound — do not proceed silently
4.3 Unit test: 5 known queries retrieve expected passages in top-8 Tests pass

Day 2: LoRA fine-tune (C3 fix — training data source)

Step Action Acceptance
4.4a Hold out 10–20 corpus documents not used in any eval split (public_dev, calibration, private_gold). Record held-out doc_id list in TRAINING_RECORD.md. Held-out doc list committed; hash recorded
4.4b Generate synthetic QA from held-out docs via teacher model (GPT-5 or Claude): ~500–1,000 pairs with citation-grounded answers. Synthetic QA set committed (gitignored path: reliability-core/finetune/synthetic_qa.jsonl)
4.4c Human spot-check 100 synthetic items (domain expert, 0.25 day): verify answerability, citation grounding, and no eval-set leakage. Reject rate >15% → regenerate. Spot-check log in TRAINING_RECORD.md
4.4d Exclusion manifest: hash-compare synthetic QA against public_dev, calibration, private_gold. Zero overlap required. Exclusion manifest written to TRAINING_RECORD.md with hashes
4.5 Write reliability-core/finetune/lora_config.yaml per Week 4 §3 Config committed
4.6 Train: Qwen 3 32B, LoRA rank 16, alpha 32, target modules q/k/v/o/gate/up/down, lr 1e-4 cosine, 2–3 epochs, early stop Training completes; held-out loss curve recorded
4.7 Write TRAINING_RECORD.md: training-set hash, held-out doc list, synthetic-QA spot-check log, exclusion-manifest hash, LoRA checkpoint hash, base model revision Committed

Gate: Training-data isolation verified by hash comparison. If overlap >0, stop and rebuild. This is the single most important gate in Sprint 0.

Fallback if second engineer absent: Steps 4.4a–4.4c add ~1.5 days solo. Shift verifier work to Week 5 Days 1–2 and compress iteration to 2 cycles. Do not cut the spot-check.

Day 3–4: Verifier loop and decision rule

Step Action Acceptance
4.8 Write reliability-core/prompts/generate.md with atomicity instruction; hash it Prompt hash recorded in config.yaml
4.9 Write reliability-core/prompts/verify.md with SUPPORTED/PARTIAL/UNSUPPORTED/WRONG_SOURCE labels; hash it Prompt hash recorded
4.10 Implement reliability-core/verifier.py: claim decomposition, cross-check top-2 other passages, decision rule (keep/re-map/re-prompt/strip) per Week 4 §4 Unit tests: 10 hand-crafted (claim, passage, expected-label) fixtures
4.11 Implement reliability-core/schemas/{answer,abstain}.json with source_id pattern enforcement Pydantic validation rejects malformed source_id
4.12 Implement reliability-core/pipeline.py: retrieval → generation → parse → verify → decide → abstain, with trace at every stage Runs on 10 public_dev items, produces schema-valid output + trace

Day 5: Calibration

Step Action Acceptance
4.13 Implement reliability-core/abstention.py: composite confidence = 0.4×retrieval_sufficiency + 0.6×verification_pass_rate Confidence ∈ [0,1]
4.14 Run full pipeline on calibration.jsonl (35 items); record confidence + answerable label per item calibration/results.jsonl produced
4.15 Sweep τ 0.0→1.0 in 0.02 steps; compute TPR/FPR curve; select largest τ with TPR≥0.80 and FPR≤0.10 calibration/THRESHOLD.json with full curve + selection
4.16 Freeze τ. No re-tuning after this point. THRESHOLD.json committed; hash recorded

Week 4 gate: Pipeline runs end-to-end on public_dev; trace present for every claim; training-data isolation verified; τ frozen; public dev scorecard row produced by same code path that will run private_gold.

Risk: Verifier self-verification bias. Accepted for v1 (same model as generator); recorded on scorecard as limitation. Do not fix in Sprint 0 — it's a Sprint 1 experiment.

---

Week 5 — Run, iterate, freeze

Owner: Engineer + second engineer. Duration: 5 days.

Full spec: Week 5 Guide (delivered). Execution summary with C4, C6 fixes:

Day 1: First public_dev run + error analysis

Step Action Acceptance
5.1 Run pipeline on public_dev (100 items); score all 6 metrics baselines/results/kouka_v1/public_dev_scores.json
5.2 Implement error-attribution workflow: replay trace, assign R1/G1/V1/V2/C1/A1 code 30-item stratified failure sample coded
5.3 Build failure distribution table Top failure code identified

Day 2–4: Iteration cycles (max 3)

Cycle template (per Week 5 §2):

1. Pick at most 2 changes from the allowed list (prompt wording, verifier cross-check top-n, partial-reprompt logic, confidence weights, schema tightening).
2. Implement change; record new prompt hash.
3. Re-run on public_dev; diff scores.
4. If change affects verifier → re-select τ on calibration.jsonl only.
5. Log in reliability-core/ITERATION_LOG.md with before/after metrics and keep/revert decision.

Convergence criterion: no metric moves >2 points between the last two cycles.

Iteration budget: 3 cycles. If not converged, freeze anyway and report residual error profile.

Day 5: Freeze (C4, C6 fixes)

Step Action Acceptance
5.4 Verify all 7 freeze criteria (Week 5 §4) Checklist complete
5.5 Compute v1_config_hash = SHA-256(config.yaml + LoRA checkpoint + prompt hashes + retriever_config_hash) Recorded
5.6 git tag kouka-v1-frozen-<date>; sign with GPG or signed commit Tag exists; signature verifiable
5.7 Write FROZEN.md: date, config hash, cycle count, public_dev metrics, accepted limitations, exceptions Committed
5.8 Copy frozen config to reliability-core/checkpoints/v1/frozen_config.yaml (immutable) Committed
5.9a Push freeze commit to public remote (git push origin kouka-v1-frozen-<date>). Contents remain gitignored; commit hash + timestamp become publicly immutable. Commit visible on public remote; hash recorded in FROZEN.md
5.9b Document the timestamp artifact: commit URL + timestamp in FROZEN.md Committed

Gate: Freeze commit signed and pushed to public remote; pre-registration hashes unchanged since Week 3.

Private_gold run (Day 5, after 5.9a/5.9b)

Step Action Acceptance
5.10 Pre-flight checklist (Week 5 §5) All items checked
5.11 Run python -m harness.runner --mode=final --freeze-tag=kouka-v1-frozen-<date> RUN_SEAL.json written with sealed: true
5.11a Immediately OpenTimestamps RUN_SEAL.json (or email to auditor with signed timestamp) BEFORE opening any results file External timestamp verifiable; hash recorded in FROZEN.md
5.12 Post-run validation: n==430, no silent drops, parse-failure rate reported All checks pass
5.13 Generate scorecard via harness/report.py Three tables produced (C2 headline, C1 diagnostic, provenance)
5.14 Score pre-registration predictions; mark hit/miss No editing of predictions
5.15 Hash results: sha256sum baselines/results/kouka_v1/* > results_hash.txt Committed alongside FROZEN.md
5.16 Kill criterion check (C6 fix): if sealed results show Kouka does not beat GPT-5 and Claude on citation precision AND abstention TPR at comparable cost, stop and pivot before Phase 1. Document the decision in FROZEN.md either way. Decision recorded; if failed, raise does not open

Week 5 gate: One-shot rule honored; iteration log complete; private_gold sealed; scorecard generated by script; kill criterion evaluated.

Risk: Temptation to re-run after seeing private_gold. Forbidden. A sealed run with honest residual errors is the artifact; a re-run is not.

---

Week 6 — Package, audit, partner pipeline

Owner: Founder + engineer. Duration: 5 days.

Full spec: Week 6 Guide (delivered, with corrections). Execution summary with M10 fix (auditor budget/fallback):

Day 1–2: Reproduction package

Step Action Acceptance
6.1 Assemble scorecard/repro/: METHODOLOGY.md, INSTRUCTIONS.md, PREREGISTRATION.md, harness/, public_dev.jsonl, schema.json, corpus_manifest.json, baselines/results/ (public), scorecard.md+pdf, FROZEN.md, VALIDATION.md, LICENSE All files present; no private content
6.2 Test INSTRUCTIONS.md: fresh clone + API keys + corpus → public scorecard reproduced in <1 day Internal reproduction succeeds within temp-0 variance band
6.3 Build NDA package: private_gold.jsonl, calibration.jsonl, prompts/, config.yaml, finetune/, THRESHOLD.json, private_scorecard.md Package complete; no gaps

Day 3–4: Auditor engagement (M10 fix)

Step Action Acceptance
6.4 Shortlist 6–8 independent auditors (academic eval labs → independent AI audit firms → standards-body reviewers) Specific names, not orgs
6.5 Send 1-page brief: what Kouka is, certification ask (4 items), timeline (3–4 weeks), fee range ($25K–$75K) Brief sent to top 3
6.6 Calls with top 3; engage two in parallel through scoping to avoid one-week slip Two scoping calls complete
6.7 Send NDA including: reliance letter for named investors; certification scope-limitation clause (auditor's words, not endorsement of model quality) NDA signed by primary auditor
6.8 Deliver NDA package Auditor confirms receipt; reproduction begins

Fallback (M10): If no auditor will sign a reliance letter at ≤$75K, raise at **$50M–$100M base without the $150M stretch**. The certification strengthens the Series A rather than the Sprint 1 round. Document the decision in RELEASE_PLAN.md.

Day 5: Design-partner pipeline

Step Action Acceptance
6.9 Build partners/DESIGN_PARTNER_PIPELINE.md with 8–10 qualified financial-services partners (bank, broker-dealer, asset manager, insurance; SR 11-7 context; $100K–$500K ACV range) Pipeline doc with: partner, vertical, stage, champion, next step, est. ACV, MOU status
6.10 Calculate weighted pipeline per Rule 1(b) (C5 fix): Σ(est. ACV × conversion probability) for partners at Eval stage or later. Target ≥$6M–$10M requires ~20+ partners at ≥$500K expected ACV with ≥40% conversion, OR Rule 1(a): ≥1 signed MOU with conversion price. Document arithmetic and Rule 1(a)/(b) status Coverage number documented; gap to target explicit
6.11 Draft pilot one-pager (3 tiers: Evaluation free, Pilot $25K–$100K w/ MOU + conversion price, Production $100K–$500K/yr) One-pager ready to send
6.12 Write RELEASE_PLAN.md with 4 phases (Phase 0 auditor delivery Wk6; Phase 1 Sprint 0 raise window opens Wk7–8; Phase 2 public Wk9–10; Phase 3 certification release Wk10–12) Plan committed

Week 6 gate: Package runs clean; auditor engaged with signed NDA; 8+ qualified design partners in pipeline; release plan committed; Rule 1 status documented.

---

Weeks 7–9 — Auditor reproduction (parallel work)

Owner: Auditor (primary); Engineer on-call for package questions. Founder: design-partner outreach.

Week Auditor Kouka
7 Reproduce public_dev; verify PREREGISTRATION hashes; verify RUN_SEAL external timestamp Sprint 0 raise window opens (Phase 1) — private release to active investors; design-partner meetings
8 Reproduce private_gold; verify training-data isolation by hash Design-partner MOUs in negotiation; pilot pricing finalized
9 Draft certification letter; send to Kouka for factual accuracy review (not approval) Finalize Sprint 1 execution plan; confirm Rule 1 evidence status

Hard rule: no post-freeze changes to reliability-core, prompts, threshold, or training. If a defect is found, it becomes a Sprint 1 finding, not a Week 7 fix.

---

Week 10 — Certification

Step Action Acceptance
10.1 Receive signed certification letter (4-item scope) Letter in hand
10.2 Append certification to scorecard (public + private versions) Phase 3 release ready
10.3 Confirm Rule 1 evidence status: signed MOU with conversion price OR weighted pipeline ≥$6M–$10M Documented in partners/RULE_1_EVIDENCE.md
10.4 Sprint 0 close-out: sealed scorecard, certified audit, reproduction package public, pipeline documented All deliverables complete

Sprint 0 outcome: Kouka now has the artifact that prices at $10M–$20M. The Sprint 0 raise window opened at Phase 1 (Week 7–8) on in-progress audit; Phase 3 certification strengthens terms mid-process.

Kill criterion (C6): evaluated at Week 5 Day 5 post-run, before the raise window opens. If the certified scorecard shows Kouka does not beat GPT-5 and Claude on citation precision and abstention TPR at comparable cost, the correct move is to stop or pivot — not to raise on the artifact.

---

SPRINT 1 EXECUTION — Validation and First Revenue (Months 2–6, Series A period)

Note (M3): This is the execution period funded by the Sprint 0 raise window (Weeks 7–10). It is not the raise itself. Valuation gate at Sprint 1 close: $50M–$100M base; $150M stretch only if Rule 1 satisfied.

Goal: Move from "self-reported certified result" to "externally deployed, paid pilot revenue."

Definition of done: 3–5 paid pilots converted from design partners; 2–3 named case studies with measured error profiles; $100K–$500K pilot revenue; production-ready API and integration layer.

---

Sprint 1 — Budget and runway (M9 fix)

Line item Monthly 5-month total
Team (tech lead, second engineer, solutions engineer, 0.5 SRE, 0.25 designer) $120K–$180K $600K–$900K
Compute (vLLM serving, retrieval, judges) $10K–$20K $50K–$100K
Audit follow-up + compliance advisor — $25K–$75K
Sales/marketing (conferences, case studies) $10K–$20K $50K–$100K
Legal (DPAs, MOUs, enterprise contracts) $5K–$10K $25K–$50K
Total  $750K–$1.15M

Funded by: Sprint 0 raise window ($3M–$8M at $50M–$100M pre-money), providing 18–24 months runway to the Sprint 3 gate. Sprint 1 spend is ~30–40% of the raise; the remainder funds Sprint 2.

---

Sprint 1 — Engineering workstreams

Workstream A: Production hardening of reliability core

Owner: Tech lead + second engineer. Duration: Weeks 1–8.

Week Step Acceptance
1–2 Extract reliability core into a production service: FastAPI app, /answer endpoint, request/response schemas, request tracing Service runs in Docker; smoke test via curl
2–3 Model serving: vLLM for Qwen 3 32B + LoRA adapter; batching, streaming support; warm-pool management p95 ≤ min(2s, 1.5× Sprint 0 p95) (M5 fix)
3–4 Retrieval service: separate index per customer corpus; incremental indexing; tenant isolation Two tenant indices verified non-overlapping
4–5 Verifier loop as a separate service (for cost control and future cross-model upgrade); retry/fallback logic Verifier failures do not drop the request
5–6 Observability: per-request trace export (OpenTelemetry), latency histograms, error rates, cost tracking per request Dashboard shows p50/p95, error rate, cost/1K
6–7 Rate limiting, auth (API keys), quota enforcement Load test: 100 concurrent requests, no failure
7–8 HA: multi-AZ deployment, health checks, graceful shutdown; document SLO (p95 ≤ min(2s, 1.5× Sprint 0), 99.5% availability at launch, 99.9% by Sprint 2 Month 10) Chaos test: kill one instance, no dropped requests

Gate: staging.kouka.ai/answer responds to authenticated requests with schema-valid output; p95 meets unified target; trace exportable.

Scope note (S1): On-prem deployment is scoped to Sprint 3, not Sprint 1–2. It is a separate product with its own support model.

Workstream B: Customer integration layer

Owner: Solutions engineer + designer. Duration: Weeks 3–12.

Week Step Acceptance
3–4 Integration patterns: (1) REST API, (2) SDK (Python + TypeScript), (3) document upload + batch mode SDK example runs against staging
4–5 Customer corpus ingestion: PDF/HTML/DOCX parser, chunking, indexing pipeline; admin UI for corpus upload A 500-doc corpus ingests in <30 min
5–6 Per-customer evaluation harness: customer provides 20–50 of their own Q&A pairs; Kouka produces a reliability report against them Report PDF generated per customer
6–8 Pilot dashboard: usage, cost, abstention rate, top error categories, sample failures for review Customer sees their own metrics
8–12 Integration support for each pilot customer: Slack channel, weekly error review, custom metrics Pilot SLAs met

Gate: First pilot customer ingests their corpus and runs their own eval within 2 weeks of kickoff.

Workstream C: Compliance and documentation

Owner: Solutions engineer + founder. Duration: Weeks 4–12.

Week Step Acceptance
4–5 SR 11-7-aligned model documentation template: model description, validation methodology, limitations, monitoring plan Template reviewed by one compliance advisor
5–6 Per-customer reliability report: certified benchmark + customer-eval results + error analysis + monitoring plan Report template populated from a real pilot
6–8 Data handling: encryption at rest/transit, PII redaction in logs, data retention policy, DPA template Security questionnaire answerable
8–10 SOC 2 readiness gap assessment (not full SOC 2 until Sprint 2); document gaps Gap report + Sprint 2 remediation plan
10–12 Audit support: log retention, model version tracking, change-management process Ready for a customer's internal audit

Gate: One pilot customer's compliance team accepts the reliability report and security documentation.

Workstream D: Multi-domain groundwork (research, not production)

Owner: Second engineer (0.25 FTE). Duration: Weeks 8–16.

Week Step Acceptance
8–10 Domain #2 corpus collection (recommend: legal or healthcare compliance, chosen based on pilot demand) Corpus frozen; doc_ids assigned
10–12 Gold-set construction for domain #2: 150–250 items (smaller than Sprint 0) Inter-annotator check passes at same thresholds
12–16 Run reliability core on domain #2 without retraining; measure performance drop Report: generalization gap quantified

Gate: Documented answer to "does the architecture generalize?" — negative answer is a valid finding that informs Sprint 2 vertical strategy.

Scope note (S6): Judge-model swap experiment added: re-score 100 certified items with a second judge model; report κ and delta. If delta >5 points on any metric, re-certify. Scheduled Week 14–16.

---

Sprint 1 — Sales and partner milestones (founder-owned, engineering-supported)

Month Milestone Engineering support
2 3 design partners signed for free Evaluation tier Onboarding + corpus ingestion
2–3 First Evaluation completed with reliability report Report generation, error analysis
3–4 2 partners convert to paid Pilot ($25K–$100K each) with signed MOU stating conversion price Pilot dashboard, weekly reviews
4–5 3rd pilot signed; 2 case studies drafted (with customer approval); ≥2 MOUs signed at ≥$250K conversion price (M4 fix) Case study data extraction
5–6 $100K–$500K pilot revenue recognized; Rule 1 evidence documented ARR tracking, revenue reporting

M4 (pilot-to-production risk): Sprint 1 ends Month 6 with $100K–$500K pilot revenue. Sprint 2 Month 7–8 targets $1M ARR — a 2–10x jump contingent on pilots converting at $300K–$500K annual from $25K–$100K pilot pricing. The MOU conversion price is the primary Rule 1(a) artifact and the mitigation for this risk. Track MOU conversion prices weekly in partners/RULE_1_EVIDENCE.md.

---

Sprint 1 — Quality gates (end of Month 6)

1. Certified result deployed in production for at least 2 customers.
2. Paid pilot revenue: $100K–$500K recognized.
3. Named case studies: 2–3 approved, with measured error profiles.
4. Rule 1 status: either ≥1 signed MOU with conversion price OR weighted pipeline ≥$6M–$10M (arithmetic per C5). If neither, the Sprint 1 priced round is capped at $100M.
5. Production SLOs met: p95 ≤ min(2s, 1.5× Sprint 0 p95), 99.5% availability over trailing 30 days (M5).
6. Compliance documentation: at least 1 customer's compliance team has accepted the reliability report.
7. Multi-domain report: generalization gap quantified and documented.
8. Security posture: DPA + encryption + PII redaction in place; SOC 2 gap report ready.
9. ≥2 MOUs signed at ≥$250K conversion price by Month 5 (M4).

---

SPRINT 2 — Repeatable Revenue (Months 6–12)

Goal: Convert pilots to repeatable paid contracts; demonstrate retention and unit economics. Valuation gate: $100M–$200M base; $300M only at $5M ARR or ≥15% MoM × 3 months (Rule 2).

Definition of done: $3M–$5M ARR; GM 70%+; LTV/CAC >3x; NRR >100%; multi-tenant SaaS platform; billing and self-serve tier live.

---

Sprint 2 — Pre-work (M7 fix)

Step Action Owner Deadline
2.P1 Pricing model approved (tiers, metering units, overage policy) Founder Month 6 Week 2 — before billing implementation starts
2.P2 SRE offer accepted; start Month 6 Week 1 Founder Month 5
2.P3 SOC 2 auditor selected; scoping call complete SRE + founder Month 8

M7 rationale: Billing infrastructure (Workstream A Month 7–8) cannot be built without price points, tiers, and metering units. This gate is non-negotiable.

---

Sprint 2 — Engineering workstreams

Workstream A: Multi-tenant platform

Owner: Tech lead + second engineer + SRE. Duration: Months 6–10.

Month Step Acceptance
6–7 Tenant isolation: per-tenant retrieval index, per-tenant model config (if needed), per-tenant quota, per-tenant audit log Two tenants verified isolated at storage + compute + logging
7–8 Billing infrastructure: usage metering (tokens, requests, documents), Stripe integration, invoice generation, dunning — built against pricing approved at 2.P1 End-to-end: signup → use → invoice → payment
8–9 Self-serve onboarding: signup, API key issuance, quickstart docs, sandbox tier (rate-limited free) New user goes from signup to first successful API call in <10 min
9–10 Admin console: tenant management, usage dashboards, support tools, feature flags Support can resolve a customer issue without engineering
10 Enterprise availability: 99.9% SLO (scope note S5); SSO (SAML/OIDC), RBAC, audit log export, VPC peering option First enterprise customer onboarded via SSO
10–12 Disaster recovery (scope note S9): backup/restore, RPO ≤15 min, RTO ≤4 hours; quarterly restore drill DR drill completed
10–12 Support tiering (scope note S10): Tier 1/2 support, 4-hour response SLA for enterprise, documented escalation Support runbook committed

Gate: Two tenants, one self-serve and one enterprise, running simultaneously with isolated data and correct billing. Enterprise SLO 99.9% demonstrated over 30 days.

Workstream B: Reliability core v2

Owner: Tech lead. Duration: Months 6–10.

Month Step Acceptance
6–7 Cross-model verifier: replace self-verification with an independent verifier (e.g., Claude or a larger open model); measure and report delta vs v1 Delta documented: faithfulness, citation precision, cost
7–8 Reranker: add cross-encoder reranker; measure delta vs v1 on private_gold If delta positive, integrate; if not, document and keep v1 retrieval
8–9 Domain #2 production support: if generalization gap acceptable, productionize; if not, decide retrain vs reject Decision documented
9–10 Automated regression suite: run the certified benchmark on every model/config change in CI; alert on degradation CI blocks deploy if scorecard metric drops >2 points

Gate: v2 certified on the same benchmark; delta vs v1 published internally; CI regression gate active.

Workstream C: SOC 2 Type II (start audit window)

Owner: SRE + founder. Duration: Months 8–12.

Month Step Acceptance
8 Choose auditor; scoping call; remediation of Sprint 1 gap report Auditor engaged; remediation plan committed
9–11 Implement controls: access management, change management, incident response, vendor management, monitoring All controls operating
11–12 Audit window opens (Type II requires 3–6 months observation) Audit observation period begun

M6 risk: 3-month window (Sprint 2 Month 11 → Sprint 3 Month 14) is at the bottom of the standard range. If the auditor requires 6 months, the report slips to Month 15–16. Mitigation: controls must be operating by Month 9, not Month 11, so a 6-month window can start Month 9 if required. Sprint 3 gate (SOC 2 Type II report) moves to Month 15 in that case; category-default evidence timeline extends accordingly.

Note: SOC 2 Type II report not available until Sprint 3. Sprint 2 gate is "audit underway with controls operating."

Workstream D: API and developer experience

Owner: Solutions engineer + designer. Duration: Months 7–11.

Month Step Acceptance
7–8 API v1 stable: versioning, deprecation policy, changelog Breaking changes require v2
8–9 SDK GA: Python, TypeScript, with tests, retries, streaming Published to PyPI + npm
9–10 Documentation site: quickstart, API reference, integration guides, reliability methodology Docs complete; search works
10–11 Webhooks: answer-complete, eval-complete, error events Webhook delivery reliable with retries

Gate: An external developer can integrate Kouka without talking to Kouka.

---

Sprint 2 — Sales and revenue milestones

Month Milestone
6–7 Convert 2 pilots to annual contracts ($100K–$500K each); first case study published
7–8 $1M ARR; 10+ paying customers (mix of enterprise + API)
8–9 Self-serve tier live; first self-serve conversions; GM tracked at 65%+
9–10 $2M–$3M ARR; NRR >100% (existing customers expanding)
10–11 First multi-year enterprise contract signed
11–12 $3M–$5M ARR; GM ≥70%; LTV/CAC ≥3x; Rule 2 evidence documented

Rule 2 evidence file (finance/RULE_2_EVIDENCE.md) updated monthly: ARR, MoM growth rate, gross margin, LTV/CAC, NRR.

---

Sprint 2 — Quality gates (end of Month 12)

1. ARR: $3M–$5M recognized.
2. Gross margin: ≥70%.
3. LTV/CAC: ≥3x.
4. NRR: >100%.
5. Rule 2 status: if ARR <$5M and growth <15% MoM × 3 months, Sprint 2 top of band is $150M, not $200M. If growth is above threshold, $200M–$300M is reachable.
6. Multi-tenant platform: 2+ enterprise tenants live with isolated data; 99.9% SLO demonstrated.
7. v2 certified with delta vs v1 reported.
8. SOC 2 controls operating since Month 9; audit observation period begun.
9. Self-serve tier live with ≥10 paying self-serve accounts.
10. Pricing model approved and reflected in billing (2.P1 satisfied).
11. DR: RPO/RTO targets met; restore drill completed.
12. Support: tiering documented; enterprise SLA in place.

---

SPRINT 3 — Scale (Months 12–24)

Goal: Reach $10M–$15M ARR; category-default evidence in first vertical; multi-domain proven. Valuation gate: $300M–$450M base; $600M only with category-default evidence.

Definition of done: $10M–$15M ARR; audited reliability at scale; multi-year enterprise contracts; SOC 2 Type II complete; 2+ verticals in production; NRR >110%.

---

Sprint 3 — Engineering workstreams

Workstream A: Scale infrastructure

Owner: SRE + engineers. Duration: Months 12–18.

Month Step Acceptance
12–13 Capacity planning: model serving cost per 1K queries at scale; identify cost-reduction levers Target: <50% of Sprint 2 cost/1K at 10x volume
13–16 Model optimization sequenced (scope note S2): quantization (Months 13–14), speculative decoding (Months 14–15), KV cache optimization (Months 15–16) p95 latency unchanged; cost reduced
14–15 Multi-region deployment: US, EU (for data residency); region-aware routing EU customer data stays in EU
15–16 Autoscaling: request-based + GPU-based; scale-to-zero for idle tenants Cost reduction at low utilization
16–18 Reliability engineering: error budget, incident response, post-mortems, on-call rotation 99.9% availability over trailing 90 days

Gate: 10x Sprint 2 volume handled at <50% incremental cost per query.

Workstream B: Vertical #2 and #3 production

Owner: Tech lead + solutions engineers. Duration: Months 12–20.

Month Step Acceptance
12–14 Domain #2 productionized: corpus, gold set, customer pilots 2 pilot customers in domain #2
14–16 Domain #2 certified: internal certification (default); external audit optional at $25K–$75K (scope note S3) Certification documented; delta vs domain #1 reported
16–18 Domain #3 selection + research (healthcare compliance or legal) Corpus + gold set + generalization report
18–20 Domain #3 productionized if generalization gap acceptable 1 pilot customer in domain #3

Gate: 2 verticals in production with paying customers; generalization gap documented for each.

Scope note (S3): Per-domain external certification is not budgeted in Sprint 3 base plan. Default is internal certification (same methodology, same thresholds, no external auditor). External certification is a separate decision with its own budget ($25K–$75K per domain, 3–4 weeks).

Workstream C: Enterprise and compliance

Owner: SRE + founder. Duration: Months 12–20.

Month Step Acceptance
12–14 SOC 2 Type II report received (or Month 15–16 if 6-month window required — M6) Report in hand; shared with enterprise prospects
14–18 HIPAA readiness (scope note S4): BAA template, PHI handling, encryption, 3–6 month timeline Ready for first HIPAA customer
16–22 FedRAMP readiness assessment (scope note S4): gap report only; not authorization Gap report; Sprint 4 decision
18–22 ISO 27001 readiness (if EU enterprise demand) Certification or readiness report

Gate: SOC 2 Type II complete; one additional compliance framework ready.

Scope note (S4): HIPAA readiness is 3–6 months, not 2. FedRAMP readiness alone is 3–6 months and $200K–$500K; full authorization is 12–18 months and $1M–$5M. Only readiness is scoped here.

Scope note (S7): GDPR — add "DPIA and EU representative appointed before first EU customer" as a gate before EU launch in Month 14–15.

Workstream D: Platform API and ecosystem

Owner: Solutions engineer + designer. Duration: Months 14–22.

Month Step Acceptance
14–16 Evaluation-as-a-Service API: customers can run their own reliability eval using Kouka's harness API live; 5+ external users
16–18 Certification program: certify third-party models against Kouka's benchmark First external model certified
18–20 Partner integrations: Snowflake, Databricks, Palantir, Bloomberg (domain-dependent) 2+ integrations live
20–22 Developer ecosystem: public eval leaderboard, community benchmark submissions 10+ community submissions

Note: Evaluation-as-a-Service and certification are the strategic fork flagged earlier — higher margin, potentially higher multiple. Do not include in ARR projections until first paid external customer.

Gate: 5+ external users on eval API; 1 external model certified; 2 partner integrations live.

---

Sprint 3 — Sales and revenue milestones

Month Milestone
12–14 $5M–$7M ARR; first multi-year enterprise contract renewed
14–16 $7M–$9M ARR; NRR >110%; domain #2 first paying customer
16–18 $9M–$11M ARR; 2+ verticals in production
18–20 $11M–$13M ARR; first Eval-as-a-Service revenue
20–22 $13M–$15M ARR; category-default evidence in vertical #1
22–24 $15M+ ARR; audited reliability at scale; multi-year contracts ≥30% of ARR

Category-default evidence file (strategy/CATEGORY_DEFAULT_EVIDENCE.md): NRR >120%, ecosystem adoption (partners, integrations, community), independent audits at scale, multi-domain production. Each item evidenced with a customer or third-party artifact.

---

Sprint 3 — Quality gates (end of Month 24)

1. ARR: $10M–$15M recognized.
2. NRR: >110%.
3. Multi-year contracts: ≥30% of ARR.
4. SOC 2 Type II complete (or exception documented per M6).
5. 2+ verticals in production with paying customers.
6. Audited reliability at scale: third-party audit of production reliability metrics (uptime, accuracy on customer evals, error profiles) over trailing 6 months.
7. Category-default evidence: at least 3 of 4 (NRR >120%, ecosystem adoption, independent audits at scale, multi-domain) evidenced.
8. Eval-as-a-Service with ≥5 external users and ≥1 paid external customer.

Valuation gate: if category-default evidence is complete, $600M stretch is reachable. If not, base band $300M–$450M applies.

---

SPRINT 4 — Category Standard (conditional, Months 24+)

Goal: Category-default status; $750M+ valuation. Not a planned sprint — an outcome earned by evidence.

Entry criteria: Sprint 3 gates all met, plus at least 3 of 4 category-default evidence items.

Engineering workstreams (scoped only if entry criteria met):

· Standards engagement: contribute Kouka's reliability metric to a standards body (NIST AI RMF, ISO 42001 working group, or a financial-services consortium). Goal: Kouka's metric becomes the reference metric.
· Certification as a product: certify third-party models at scale; certification revenue line.
· Platform ecosystem: marketplace of certified models, eval suites, domain corpora.
· International expansion: EU, APAC regions with local compliance.

Valuation gate: $750M+ requires all of: $25M+ ARR, NRR >120%, ecosystem lock-in (certification revenue or platform marketplace), independent audits at scale, and evidence that Kouka is the default reliability layer — not just one that works.

---

Cross-sprint engineering standards

Code quality

· All production code has unit tests (≥80% coverage on reliability core).
· Integration tests for every API endpoint.
· CI: lint, type-check, unit tests, integration tests, regression eval (Sprint 2+).
· Code review: every PR reviewed by one other engineer.
· ADRs (architecture decision records) for any decision that changes the reliability core, retrieval, or verifier.

Security

· Secrets in a vault (AWS Secrets Manager or equivalent); never in code or env files.
· Dependency scanning in CI (Dependabot or Snyk).
· Annual penetration test (Sprint 2+).
· Incident response plan documented and rehearsed (Sprint 2+).

Data handling

· Customer data encrypted at rest (AES-256) and in transit (TLS 1.3).
· PII redaction in all logs.
· Data retention policy per customer contract.
· DPA template for all customers.
· GDPR (S7): DPIA and EU representative appointed before first EU customer.

Model lifecycle

· Every production model version is tagged, hashed, and recorded in MODEL_REGISTRY.md.
· Every model change runs the regression eval; a drop >2 points on any certified metric blocks deploy.
· Rollback plan for every model change.
· License note (S8): Qwen 3 is Apache 2.0 — commercial API use permitted. Confirmed in README.md.

Observability

· Every request traced (OpenTelemetry).
· Dashboards: latency, error rate, abstention rate, cost per request, per-tenant usage.
· Alerts: p95 >target, error rate >1%, cost anomaly, model regression.

Documentation

· API reference: OpenAPI spec, auto-generated.
· Integration guides: per customer type (enterprise, self-serve, partner).
· Methodology: public, versioned.
· Incident post-mortems: public (redacted) if customer-facing.

---

What this plan does not do

· Does not guarantee revenue. The revenue milestones are targets; the market may convert slower or faster. Engineering gates are within Kouka's control; revenue gates are not.
· Does not include pricing strategy. Pricing is founder-owned; engineering supports metering and billing but does not set prices. Pricing must be approved by Month 6 Week 2 (M7) before billing implementation.
· Does not include legal entity structure, fundraising process, or investor relations. Those are outside engineering scope.
· Does not include the Sprint 1–3 valuation assumptions. See /PLAN.md. Engineering builds artifacts; the ladder prices them.
· Does not include external per-domain certification budget (S3). Internal certification is the default; external audit is a separate decision.

---

Handoff checklist

Before this document is handed to the dev team, confirm:

· ☐ /PLAN.md has Rules 1 and 2 with corrected units (C5): Rule 1(b) weighted pipeline ≥$6M–$10M requires ~20+ partners at ≥$500K expected ACV with ≥40% conversion, OR Rule 1(a) one signed MOU with conversion price.
· ☐ Sprint 0 budget: $25K–$60K build + auditor $25K–$75K (M10) + legal $2K–$5K = $52K–$140K total, itemized.
· ☐ Domain-expert contractor engaged for Week 2, with rubric and worked examples delivered.
· ☐ Auditor shortlist (6–8 names) prepared before Week 5.
· ☐ Second-engineer hiring started Week 1 (C7); offer by Week 3; start by Week 5. Fallback plan documented for solo Weeks 4–5.
· ☐ Solutions engineer offer by Week 8; designer contract Month 2 Week 1; SRE offer Month 5, start Month 6 Week 1 (M8).
· ☐ Sprint 1 budget and runway confirmed (M9): $750K–$1.15M over 5 months, funded by $3M–$8M raise.
· ☐ Pricing decision gate scheduled for Sprint 2 Month 6 Week 2 (M7).
· ☐ Acquisition status resolved or mitigation plan in place (contractor carries Week 2; second engineer is Week 5 hire if needed).

The one thing the dev team must internalize: the artifacts in Sprint 0 are the only thing that moves valuation from $0–$5M to $10M–$20M. Everything else — Sprints 1–4, revenue, scale — is built on the credibility of that first sealed, certified scorecard. Protect the Week 2 gold set, the Week 4 training-data isolation, and the Week 5 one-shot discipline. Those three gates are where plans like this die.