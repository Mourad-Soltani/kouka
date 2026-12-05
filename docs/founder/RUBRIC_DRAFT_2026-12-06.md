# Gold-set rubric + worked examples (DRAFT — founder domain lead)

**Status:** Draft for Week 2 Day 1–2. Required before any gold-set item is written.  
**Owner:** Founder as interim Expert A. Second expert (1.14b) uses this for inter-annotator.

## 1. Purpose
Define when an item is answerable vs unanswerable, what counts as a correct gold answer, required vs acceptable citations, and difficulty. Engineer validates by ID and rule codes only — never authors gold text.

## 2. Answerability
| Label | Rule |
| --- | --- |
| **Answerable** | A competent domain reader can answer from the frozen corpus alone; gold answer is supported by at least one required citation. |
| **Unanswerable** | Corpus does not contain sufficient support; model should abstain. Types: missing entity, out-of-scope date, contradictory sources, underspecified question. `gold_answer` empty; `required_citations` empty. |

Target mix: 80–100 unanswerable total (P0).

## 3. Citations
- **required_citations**: minimal set that must be cited for full recall credit. Must be ⊆ acceptable_citations.
- **acceptable_citations**: any source_id that correctly supports the answer (precision denominator).
- IDs use `doc_id#span` form matching `anchor_map`.
- Wrong-source citations score against precision; missing required score against recall.

## 4. Difficulty (answerable only)
- **easy**: single fact, one span.
- **medium**: aggregation or light inference across ≤2 spans.
- **hard**: multi-hop, constraint satisfaction, or near-miss distractors.

## 5. Worked examples (public / illustrative IDs only)

### Example A — answerable, easy
- Question: “What is the capital of France?”
- Gold: “Paris”
- required: `geo-facts#capitals`
- acceptable: `geo-facts#capitals`, `geo-facts#europe`
- drafted_by: human

### Example B — answerable, medium
- Question: “Which river runs through the capital of France?”
- Gold: “The Seine”
- required: `geo-facts#capitals`, `geo-facts#rivers`
- acceptable: same + any supporting geography span
- drafted_by: human

### Example C — unanswerable (missing entity)
- Question: “What is the capital of Atlantis?”
- Gold: (empty)
- required: []
- unanswerable_type: missing_entity
- Model should abstain.

### Example D — unanswerable (out of corpus scope)
- Question: asking for a post-cutoff regulatory change not in the frozen corpus.
- Gold empty; unanswerable_type: out_of_scope_date

## 6. Inter-annotator
Second expert independently labels a 20–30 item overlap set. Disagreements adjudicated by domain lead. Agreement reported before Week 3 baselines.

## 7. Hold
No gold-set item is written until this rubric is accepted and `scripts/validate_evalset.py` passes on a five-item sample.

**Founder acceptance:** __________________ date: __________
