---
name: multi-agent-swarm-workflows
version: "1.0.0"
description: >-
  Orchestrate parallel subagents, dynamic Python run_workflow pipelines with
  token budgets, /swarm isolated workspaces, scheduled background automations,
  and fresh-eyes critique loops in Antigravity and Gemini Managed Agents.
---

# Multi-Agent Orchestration, `/swarm` & Budgeted Workflows

Choose the right parallelism primitive for the task shape instead of running everything sequentially in one bloated conversation context.

## 1. Choosing the Right Orchestration Primitive

| Scenario | Primitive | Workspace Mode | Model Tier |
| :--- | :--- | :--- | :--- |
| 1-2 isolated research lookups, live browser UI check, or image asset | `invoke_subagent` (`research`, `browser`, `image-generator`, `self`) | `inherit` (or `share` for isolated code edit) | `flash` for `browser`; `inherit` or `flash` for targeted lookup |
| Programmatic fan-out over N files/modules/bugs, staged pipeline, or strict token cap | `run_workflow` (`parallel`, `pipeline`, `phase`, `with_budget`) | `inherit` for read/audit; `share` or `branch` for parallel edits | `flash` (`Gemini Helium`) for workers, `inherit` for synthesizer |
| Multi-worker collaborative team board explicitly requested via `/swarm` | Native `/swarm` board | `share` for parallel authors; `inherit` for readers/verifiers | User's model by default |
| Cloud Linux sandbox execution via Gemini API / CLI | Managed Agent `antigravity-preview-09-2026` | `environment="remote"` (`v1beta`) | `gemini-4-hydrogen` default; configurable to `neon` / `carbon` |
| Standing recurring jobs (weekly sweeps, morning digests, health audits) | Antigravity `/schedule` / `automation` skill | Dedicated automation conversation | `Orchestrator (Neon)` |

> **Strict Guardrail:** Never invoke the `swarm` tool unprompted unless the user explicitly invoked `/swarm` or an active swarm already exists; use `invoke_subagent` or `run_workflow` for standard delegation.

## 2. Budgeted Fan-Out Pattern (`run_workflow`)

Always wrap parallel multi-agent fan-outs in `with_budget` using a **callable** (`async def run(scope): ...`) so all child agents bind to the budget scope. Remember that `tokens_used()["total_tokens"]` includes `cache_read_tokens`, so size `max_tokens` realistically alongside `max_agents` and `max_seconds`:

```python
phase("Discover")
targets = await agent(
    "List module directories under src/ that handle external webhooks. Paths only.",
    schema={"type": "array", "items": {"type": "string"}},
    role="Module Mapper",
    model="flash",
)

phase("Parallel Security Audit")
async def run_audit(scope):
    reviews = await parallel(targets, lambda m: agent(
        f"Audit {m} for auth bypass, replay attacks, and unhandled rejections. Return <=4 bullets or 'PASS'.",
        schema={"type": "string"},
        role=f"Audit {m}",
        model="flash",
    ))
    log("Total workflow tokens (incl. cache reads):", tokens_used(scope)["total_tokens"])
    return reviews

results = await with_budget(run_audit, max_tokens=400_000, max_agents=10, max_seconds=300)
for r in results:
    print(r)
```

## 3. Ephemeral Workspace Landing Rule (`branch` & `share`)

In `run_workflow`, both `workspace="branch"` and `workspace="share"` are **deleted immediately when the worker exits**. Every parallel editing worker MUST return a clean unified diff/patch via its `finish` schema, commit to a named git branch merged before exit, or write outputs to a designated persistent path.

## 4. Fresh-Eyes Critic Pattern (Anti-Blind-Spot Loop)

A builder agent suffers from context fixation on code or UI it just authored. Before shipping major specs, refactors, or UI builds:
1. Spawn a **fresh-context reviewer subagent** (passing **only** the spec/requirements + the git diff or rendered screenshots, **never** the builder's rationalization history).
2. Require the critic to report concrete defects (`[blocking]`, `[important]`, `[nit]`) with file/line evidence.
3. Have the builder resolve all `[blocking]` and `[important]` items, then run deterministic tests.
