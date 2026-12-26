---
name: engineering-spine-plan-to-ship
version: "1.0.0"
description: >-
  Execute disciplined software engineering from raw idea to production without
  vibe-coding drift: interactive /grill-me architecture interviews, vertical
  Mermaid specs/PRDs, vertical-slice tickets, strict SOLID/Clean Architecture
  boundaries (<300-350 lines per file), TDD implementation, and clean session
  handoffs.
---

# Engineering Spine: Idea -> Grill -> Spec -> Tickets -> TDD Ship

Never jump straight from a vague prompt into generating 1,500 lines of unverified "vibe code". Follow this 5-stage engineering spine on every feature or new project.

## Stage 1: Relentless Grilling (`/grill-me` / Discovery)
Before writing specs or code on ambiguous requirements (`Gemini 4 Carbon High` or `Neon High`):
1. Interview the user with high-leverage multiple-choice questions (`ask_question`) to lock down:
   - Domain invariants, edge cases, and failure modes
   - Data ownership, auth/tenancy boundaries, and latency/cost SLAs
   - Explicit **Out of Scope** items for v1
2. Record irreversible architectural choices as compact ADRs (Context -> Decision -> Consequence).

## Stage 2: Living Specification / PRD
Synthesize decisions into a single source-of-truth spec (`docs/SPEC.md` or PRD artifact):
- **Diagram Law:** Always draw architecture and data-flow diagrams **vertically (`flowchart TD`)** so they render cleanly on mobile and sidecar panes without horizontal clipping; quote any node label containing parentheses (`API["REST Gateway (v1)"]`).
- **Contract-First:** Define strict TypeScript/Zod, Rust, Protobuf, or JSON Schema contracts before implementation.
- **Testable Scope:** Express MVP deliverables as concrete `- [ ]` acceptance checkboxes.

## Stage 3: Vertical-Slice Atomic Tickets (`T-01..T-NN`)
Decompose the spec into vertical slices (`DB/Schema + Domain Logic + API/UI + Automated Test`), never horizontal "build all models, then all controllers, then all UI" layers:
- Each ticket must be completable and verifiable independently in `< 15` minutes by a single worker (`Gemini Helium` or `Neon Medium`).
- Declare exact files touched and verification command per ticket.

## Stage 4: Modular Clean Architecture & Red-Green-Refactor TDD
1. **Dependency Direction:** `Domain` (zero framework imports) <- `Application` (use-cases/ports) <- `Infrastructure` (DB/HTTP/SDK adapters) & `Presentation` (UI/CLI).
2. **Modularity Cap:** Keep every source file under **300-350 lines**. Split growing files by cohesive responsibility (`SRP`), never into `utils2.ts` dumping grounds.
3. **TDD Loop:**
   - **Red:** Write a failing unit/integration test asserting the slice's contract.
   - **Green:** Write the minimal idiomatic implementation to pass.
   - **Refactor:** Eliminate duplication, verify strict typing (`tsc --noEmit`, `cargo clippy`, `phpstan`, `dart analyze`), and confirm all tests stay green.

## Stage 5: Context Hygiene & Handoff (`/compact`)
When a session crosses ~60% context or shifts phases, write a concise `docs/HANDOFF.md` (Completed Tickets, Active Decisions, Known Blockers, Next Exact Command) so a fresh session or `/swarm` worker resumes with zero token waste.
