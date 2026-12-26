---
name: constitution-hooks-mcp
version: "1.0.0"
description: >-
  Author and maintain Antigravity customizations: lean <60-line AGENTS.md/GEMINI.md
  constitutions, progressive-disclosure skills, plugin.json bundles, deterministic
  hooks.json safety gates, and Stdio/Streamable-HTTP MCP servers (including local
  scrapers and browser CLIs).
---

# Constitution, Lifecycle Hooks & MCP Architecture

Turn fragile prompt wishes ("never add UTF-8 BOM", "never run destructive prod commands", "keep files small") into **deterministic harness architecture**.

## 1. Customization Layer Cake (Where Everything Belongs)

| Layer | File / Path | Context Cost | What Belongs Here |
| :--- | :--- | :--- | :--- |
| **Constitution (Rules)** | `AGENTS.md` / `GEMINI.md` (`< 60` lines, `< 24 KB`) | Injected every turn (`20K` budget) | Directory map, build/verify commands, model routing table, 4-5 non-negotiable guardrails. |
| **Skills (Progressive SOPs)** | `skills/<name>/SKILL.md` + `references/` + `scripts/` | Only `name` + `description` injected until activated | Step-by-step domain workflows, API gotchas, runnable helper scripts. |
| **Hooks (Deterministic Gates)** | `hooks.json` / `.agents/hooks.json` | `0` model tokens (runs in OS shell) | Pre-tool command blocking, post-edit lint/BOM/line-count checks, stop-gate test enforcement. |
| **MCP Servers (Live Tools)** | `mcp_config.json` | Schema lazy/eager metadata | Database inspectors, Dart/Flutter analyzer, Blender/CAD bridges, Apify Maps, Firecrawl Local. |
| **Plugin Bundle** | `plugin.json` | Single toggle unit | Packages all 4 layers above for one-click enable/disable or team distribution. |

## 2. Writing High-Signal `SKILL.md` Files

- **`description` is the router trigger:** Write third-person trigger conditions stating **what** the skill does, **when** to activate it, and **when NOT** to activate it.
- **Keep `SKILL.md` <= 150 lines:** Move exhaustive parameter tables or migration manuals into `references/*.md` and complex CLI chains into `scripts/*.py` so activating a skill stays token-cheap.

## 3. Deterministic `hooks.json` Contracts (Critical Gotchas)

- **Strict `protojson` camelCase:** Hook stdin/stdout uses camelCase (`conversationId`, `toolCall`, `stepIdx`, `overwriteResult`). Unknown stdout keys cause protojson parsing to fail open and drop your output!
- **Debounce `PreInvocation`:** `PreInvocation` fires before **every** model call inside a turn (`invocationNum`: `0, 1, 2...`). Gate turn-start reminders strictly on `invocationNum == 0` so you do not inject duplicate `systemMessage` steps after every tool call.
- **Guard `Stop` Loops:** When returning `{"decision": "continue", "reason": "..."}` from a `Stop` hook (e.g., tests not yet run), check `input["continuationActive"]` first so the hook never traps the agent in an infinite loop.
- **Native Plugin Hook Path:** Place `hooks.json` directly at the plugin root (`<plugin_dir>/hooks.json`), not inside a `hooks/` subfolder.

## 4. High-Leverage MCP & Web Tooling Stack

- **Streamable HTTP Only for Remote MCP:** Point `"url"` at Streamable HTTP endpoints (e.g., `https://mcp.apify.com` or `/mcp`). Legacy SSE-only servers require a `stdio` bridge (`mcp-remote`).
- **Token-Efficient Web Ingestion:** Prefer local/self-hosted Markdown extractors (**Firecrawl Local**) for bulk documentation/site crawling to strip nav/ads/boilerplate before tokens hit the context window, and use Antigravity's native `browser` subagent (or a local real-browser CLI) for authenticated/JS-rendered visual DOM audits.
- **Namespace MCP Server Names:** Prefix plugin MCP servers (`<plugin>-<service>`) to avoid global name collisions.
