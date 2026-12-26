---
name: decision-engine-triage
version: "1.0.0"
description: >-
  Replace slow, expensive generative LLM JSON classification with zero-output-token
  calibrated probability triage and visual hill-climb QA using gemini-decision-2.
  Use when filtering large datasets (leads, exam items, logs, UGC variants),
  making yes/no or multiple-choice gates, or scoring UI/design screenshots on a
  1-10 rubric.
---

# Decision Engine Triage & Visual Hill-Climb QA (`gemini-decision-2`)

Generative models spend output tokens and 10-30 seconds serializing JSON explanations. `gemini-decision-2` (`POST /v1beta/decisions`) evaluates **1 to 1,000 independent questions** over shared text, image, audio, video, or PDF input in **one sub-second pass** with **0 output tokens** (`$0.10 / 1M` input tokens).

## 1. Question Types

1. **`noul` (Calibrated Yes/No Probability):** Returns `noul` in `[0.0, 1.0]` (`P(yes)`) and `confidence`. Use for binary eligibility gates, safety checks, defect detection, and lead/content filtering.
2. **`choice` (Single-Select Routing):** Evaluates named `criteria` options and returns calibrated probabilities per option. Use for intent routing, ticket severity triage, and category labeling.
3. **`score` (Ordered Rubric Grading):** Grades against an ordered `criteria` rubric array (e.g., 1-5 or 1-10) and returns expected `score`, `probabilities`, and clustering `confidence`.

> **Critical `gemini-decision-2` Rules:**
> - Pin `api_version="v1beta"` (`genai.Client(http_options={"api_version": "v1beta"})`).
> - `noul` spans the full `[0, 1]` interval (do not clamp to `[0.01, 0.99]`).
> - `score.confidence` measures probability clustering around `score`; read `max(answer.probabilities.values())` when you need the modal bin probability.
> - Pass `resolution="ultra_high"` **only on images** (use `"low"`, `"medium"`, or `"high"` for video and PDFs).

## 2. Pattern A: High-Volume Dataset Triage ("The Nitro Filter")

Before sending records (leads, student exam answers, UGC scripts, PR files) to `Gemini 4 Neon` or `Carbon`:
1. Pack 5-20 orthogonal `noul` or `score` questions into one `client.decisions.create(...)` call per item (or run concurrent calls across rows).
2. Drop items scoring below your calibrated threshold (cutting 70-90% of downstream generative build cost).
3. Pass **only winning records** to expensive generative or media workflows.

## 3. Pattern B: The Visual Hill-Climb Ratchet (`v1 -> v2 -> v3`)

Never ship UI, landing pages, 3D renders, or generated visual assets after one blind pass:
1. **Capture:** Render desktop (`1440x900`) and mobile (`390x844`) screenshots of the live UI or 3D viewport.
2. **Grade:** Run `scripts/decision_triage.py` with `gemini-decision-2` (`resolution="ultra_high"`) across 5 orthogonal rubric dimensions:
   - `visual_hierarchy` (clear focal point, spacing rhythm, zero clutter)
   - `typography_contrast` (WCAG readability, no clipped/overlapping labels)
   - `layout_integrity` (zero horizontal overflow, aligned grids on mobile & desktop)
   - `craft_originality` (free of generic AI-slop gradients/cards; matches design system)
   - `cta_clarity` (primary action unmistakable above the fold)
3. **Ratchet:** If weighted mean `< 8.7 / 10` (or any binary defect `noul > 0.3`), feed the lowest-scoring dimension back to the builder agent for targeted refinement (max 3 passes). Keep the highest-scoring revision.

## 4. Executable Helper

Run [scripts/decision_triage.py](./scripts/decision_triage.py) for instant CLI or imported Python rubric evaluation, or use `gemini-api decide -i screenshot.png "Does any text overlap or clip?"`.
