---
name: growth-ugc-outreach-automation
version: "1.0.0"
description: >-
  Build end-to-end autonomous market discovery, GeoSEO/website auditing,
  zero-output-token lead/hook triage, parallel bespoke asset & demo generation,
  and draft-only outreach pipelines inspired by the 11-node Antigravity growth
  architecture.
---

# Autonomous Growth, GeoSEO, Viral UGC & Safe Outreach Engine

Wire Antigravity's scheduler, MCP scrapers, `gemini-decision-2` triage, `/swarm` / `run_workflow` parallel builders, and multimodal studio models into a disciplined 5-phase growth pipeline.

## The 5-Phase Autonomous Pipeline

```mermaid
flowchart TD
    A["01. Scheduled Sourcing (Helium + Maps/Web MCP + Firecrawl Local)"] --> B["02. Live Site & Mobile DOM Capture (Browser Subagent)"]
    B --> C["03. Zero-Token Triage (gemini-decision-2: 0 output tokens, ~600ms)"]
    C -->|"Drop 75-85% weak fits"| D["Archive / Nurture JSON"]
    C -->|"Top 15-25% high-potential targets"| E["04. Parallel Build (run_workflow /swarm: Nano Banana 3 + Omni 1.2 + Bespoke Demo)"]
    E --> F["05. Visual Ratchet & hooks.json Draft-Only Export Gate"]
```

### Phase 1: Token-Lean Discovery & Enrichment (`Gemini Helium`)
- Trigger via `/schedule` (e.g., Monday 08:00) or on-demand target criteria.
- Pull structured entities via **Google Maps / Places API**, **Apify MCP** (`https://mcp.apify.com`), or **Firecrawl Local** (clean Markdown with nav/footer boilerplate stripped).
- Enforce **Zero Hallucinated Contacts**: Every email, URL, rating, or phone number in the JSON store must carry a verifiable `source_url` provenance field.

### Phase 2: Live Mobile & Desktop Visual Audit (`browser` Subagent)
- Visit target sites at mobile (`390x844`) and desktop (`1440x900`) viewports to capture real screenshots, broken links/404s, missing booking/CTA flows, Core Web Vitals signals, and outdated visuals.

### Phase 3: Sub-Second Triage (`gemini-decision-2`)
- Evaluate 5-8 weighted `noul` / `score` questions across every candidate (or across 50 generated UGC hooks/scripts/thumbnails for organic content engines) in one pass at **`$0.00` output token cost**.
- Advance only high-upside winners to generative production.

### Phase 4: Parallel Bespoke Asset & Demo Generation (`run_workflow` / `/swarm`)
- Fan out isolated workers per winning target or content pillar:
  1. Generate brand-matched studio imagery (`gemini-nano-banana-3`).
  2. Turn locked hero frames into `8-15s` motion reels (`gemini-omni-1.2-flash`) + optional voiceover (`gemini-3.8-flash-tts`) or background score (`lyria-4`).
  3. Build a bespoke interactive preview/redesign (avoiding recycled cookie-cutter templates) and pass the `gemini-decision-2` visual hill-climb ratchet (`>= 8.7/10`).

### Phase 5: Deterministic Draft-Only Safety Gate (`hooks.json`)
- **Non-Negotiable Outbound Law:** Never auto-send live emails, DMs, or social posts from an autonomous loop. Stage verified, schema-validated drafts (CSV/JSON/CRM staging queue) audited by deterministic `hooks.json` / verification scripts for human one-click approval.
