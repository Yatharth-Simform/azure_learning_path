---
name: ai-search-foundry-iq
description: Use whenever working with Azure AI Search (vector search, hybrid search, semantic ranking) or Foundry IQ (knowledge bases, agentic retrieval, multi-source knowledge). Trigger for Week 3 labs, any RAG pipeline, enterprise grounding, or knowledge-retrieval agent work in this repo.
---

# Azure AI Search & Foundry IQ

## Core concepts

- **Vector search**: nearest-neighbor over embeddings. Decide your embedding model
  (matches Week 1's choice) and distance metric (cosine is the common default) up front.
- **Hybrid search**: vector + keyword (BM25) combined, then re-ranked — usually
  outperforms pure vector search on real enterprise text, especially for exact terms
  (product codes, names) vector search alone tends to miss.
- **Semantic ranking**: an L2 re-ranker Azure AI Search applies on top of your initial
  hybrid results — cheap way to improve top-k precision without changing your index.
- **Foundry IQ**: the layer above raw search — a *knowledge base* that can span multiple
  sources and that an agent queries agentically (i.e., the agent decides what/how to
  query, possibly issuing multiple retrieval calls, rather than one fixed RAG call).

## RAG pipeline shape for this repo

```
Documents → Chunk → Embed → Index (Azure AI Search: vector + keyword fields)
                                      │
User query → (optional query rewrite) → Hybrid search + semantic rank → top-k chunks
                                      │
                              LLM (Week 1 Azure OpenAI client) → grounded answer
```

Evaluate with the Foundry evaluation metrics from Week 1 (groundedness, relevance) —
don't skip this for the "Enterprise RAG Solution" deliverable; ungrounded RAG output is
the single most common Week 3 failure mode.

## Important nuances

- Chunking strategy matters more than model choice for RAG quality — start with
  semantic/paragraph-aware chunking over fixed-size chunking if content is heterogeneous.
- Foundry IQ's "agentic retrieval" means the agent can issue follow-up queries against
  the knowledge base — design your knowledge base schema so a follow-up query is cheap
  (good field naming/filtering), not just your first query.
- Multi-source knowledge: keep a source/provenance field on every indexed chunk from day
  one — retrofitting citations later is painful.

## Deliverable checklist for Week 3

- [ ] Enterprise RAG Solution (indexed docs, hybrid search, evaluated for groundedness)
- [ ] Agent using Foundry IQ Knowledge Base (agentic retrieval, not a single fixed query)

## Resources
- https://learn.microsoft.com/azure/search/
- https://learn.microsoft.com/azure/foundry/agents/concepts/what-is-foundry-iq
- https://learn.microsoft.com/training/modules/introduction-foundry-iq/
