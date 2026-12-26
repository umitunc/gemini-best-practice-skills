---
name: deep-research-rag-knowledge
version: "1.0.0"
description: >-
  Architect high-accuracy knowledge retrieval, multimodal search, and autonomous
  research pipelines using Gemini 1M Long Context caching, Managed File Search,
  gemini-embedding-2 multimodal MRL vectors, and Deep Research managed agents.
---

# Deep Research, Multimodal Embeddings & RAG Architecture

Never build complex vector infrastructure when long context + caching suffices, and never stuff millions of unbounded documents into prompts when indexed retrieval is needed.

## 1. Retrieval Architecture Decision Matrix

| Corpus Profile | Recommended Architecture | Key Mechanism |
| :--- | :--- | :--- |
| Bounded, stable corpus (`< 600K` tokens) reused across turns | **1M Long Context + Context Caching** | Place stable docs at the start of the prompt prefix; preserve `thinking_level` to get 90-95% implicit cache discount |
| Multi-file document KB needing citations with zero DB infra | **Managed File Search Tool** | Create a File Search store, import docs, attach tool per turn (re-specify on `previous_interaction_id`), read `file_citation` annotations |
| Custom ACLs, hybrid BM25 + vector reranking, or multimodal corpus (text + images + audio + video + PDFs) | **Vector DB + `gemini-embedding-2`** | Unified multimodal embedding space (`3072` default MRL; `1536` or `768` supported, unit-normalized out of the API) |
| Existing text-only index or batch list-of-strings ingestion | **Vector DB + `gemini-embedding-001`** | Uses explicit `task_type` (`RETRIEVAL_DOCUMENT` / `RETRIEVAL_QUERY` / `CODE_RETRIEVAL_QUERY`); manually L2-normalize if `< 3072` dims |
| Open-ended competitive, technical, or scientific synthesis | **`deep-research-preview-04-2026`** (`-max-` for exhaustive) | `v1beta` Managed Agent with `background=True` + status polling |

## 2. Critical `gemini-embedding-2` Rules (Avoid Silent Bugs)

1. **Embed One Chunk Per Request (Do Not Pass a List Expecting N Vectors):** Unlike `gemini-embedding-001`, `gemini-embedding-2` **aggregates multiple supplied inputs in a single call into one unified multimodal vector**! Embed chunks individually with bounded async concurrency or the Batch API.
2. **Inline Task Prefix Formatting (No `task_type` Field):** Format queries and documents consistently in text:
   - Query: `task: question answering | query: How does WASM ManifoldScope prevent leaks?` (or `search result`, `fact checking`, `code retrieval`)
   - Document: `title: Memory Hygiene | text: Wrap Manifold objects in withManifoldScope...`
3. **Never Mix Spaces or Dimensions:** Persist `(model_id, output_dimensionality)` alongside every index; chunk on semantic boundaries (headings, AST functions/classes) and store source URI + line metadata for grounded citations.
