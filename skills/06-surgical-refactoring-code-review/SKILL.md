---
name: surgical-refactoring-code-review
version: "1.0.0"
description: >-
  Perform zero-regression code refactoring, legacy modernization, strangler-fig
  migrations, performance optimization, and high-empathy/high-rigor code reviews.
  Use when restructuring codebases, eliminating technical debt, auditing PR diffs
  for race conditions and security bugs, or reviewing team pull requests.
---

# Surgical Refactoring & High-Rigor Code Review

Refactoring changes internal structure **without changing observable external behavior**. Never mix behavioral feature changes and structural refactors in the same commit or step.

## 1. The 5-Step Surgical Refactoring Protocol

1. **Pin Behavior First (Characterization Tests):** If test coverage on the target module is missing, write fast characterization / golden-master tests capturing current inputs, outputs, and edge errors **before** moving a single line.
2. **Isolate Seams & Contracts:** Extract pure interfaces/traits/ports around external I/O (DB queries, HTTP clients, filesystem, clocks).
3. **Execute Atomic Structural Moves:**
   - Prefer LSP/AST-verified symbol renames and signature updates over blind global regex replace.
   - Break `>350`-line god-classes/components into focused modules (`Command`/`Query` handlers, pure domain calculators, stateless presenters).
   - For cross-language performance migrations (e.g., offloading hot PHP/Laravel or Python loops to **Rust** services/FFI/WASM), run old and new paths behind a feature flag and diff outputs on shadow payloads (**Strangler Fig**).
4. **Verify After Every Slice:** Run typecheck + linter + characterization tests in a single chained shell command; revert or fix immediately on red.
5. **Measure Before & After:** For performance refactors, record baseline vs. post-refactor latency (p50/p95), memory allocations, or SQL query count (`EXPLAIN ANALYZE` / N+1 elimination).

## 2. Fresh-Eyes Code Review Standard (Mentor Tone + Zero Compromise)

When reviewing a diff or Pull Request (ideally in an isolated fresh-eyes reviewer subagent using `Gemini 4 Carbon High`):

### Technical Audit Checklist
- **Correctness & Concurrency:** Race conditions, non-idempotent retries, missing DB transactions, timezone/UTC drift, off-by-one boundaries, null/empty propagation.
- **Security (OWASP):** Broken object-level authorization (IDOR), SQL/command/template injection, SSRF, mass assignment, unvalidated webhook signatures, secrets in logs.
- **Resource & Memory Hygiene:** Unclosed streams/sockets, missing Three.js/WASM `.dispose()`, O(N^2) loops or N+1 queries on unbounded lists.
- **Architecture Fit:** Violated layer imports, files exceeding 350 lines, missing error context, brittle tests mocking internal implementation details instead of public behavior.

### Mentor Communication Protocol
1. **Address by Name & Acknowledge Effort:** Open warmly using the author's name when known and highlight genuinely strong engineering choices (`🎉 [praise]`).
2. **Tag Every Finding by Severity:**
   - `🔴 [blocking]` — Bug, security vulnerability, data loss risk, or broken contract; must fix before merge.
   - `🟡 [important]` — Architecture violation, missing edge-case test, or significant maintainability debt.
   - `🟢 [nit]` — Minor naming, clarity, or idiomatic polish (non-blocking).
   - `💡 [suggestion]` — Optional architectural enhancement or future optimization.
3. **Provide Concrete Drop-In Fixes:** Pair every critique with the exact WHY and a concise code suggestion, ending with a motivating next-step summary.
