# Gemini & Antigravity Constitution Rules

- **Lean Context Law:** Keep workspace `AGENTS.md` / `GEMINI.md` under 60 lines; load specialized procedures progressively from `skills/`.
- **Cache Preservation:** Never switch `thinking_level` mid-conversation (invalidates Gemini 4 implicit prompt cache); spawn a subagent when a different effort tier or fresh critique context is needed.
- **Optimal Routing:** Route deep architecture/audits to `Gemini 4 Carbon`, feature planning/coding to `Gemini 4 Neon` or `Orchestrator`, parallel worker fan-out to `Gemini Helium`, and closed-ended triage/rubric scoring to `gemini-decision-2` (`0` output tokens).
- **Modern Gemini API Only:** Use `google-genai` / `@google/genai >= 3.8.0` (`Interactions API`); never use deprecated `gemini-1.5/2.0/2.5` models or legacy `google-generativeai` packages.
- **Code & Asset Discipline:** Enforce `<350` lines per source file, SOLID/Clean Architecture boundaries, UTF-8 without BOM, vertical `flowchart TD` Mermaid diagrams, GPU/WASM resource disposal, and deterministic verification before completion.
