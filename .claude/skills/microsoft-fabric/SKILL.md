---
name: microsoft-fabric
description: Use whenever working with Microsoft Fabric (OneLake, Lakehouse, Data Warehouse, Real-Time Intelligence), Fabric Data Agents, or Fabric IQ (ontologies, semantic layer). Trigger for Week 4 labs, any enterprise-data-connected agent, or Fabric Data Agent POC work in this repo.
---

# Microsoft Fabric, Fabric Data Agents & Fabric IQ

## Core concepts

- **OneLake**: the single tenant-wide data lake behind all Fabric workloads — one copy of
  data, multiple compute engines read it (no separate data movement per workload).
- **Lakehouse vs Data Warehouse**: Lakehouse = files + Spark + Delta tables, good for
  varied/unstructured data and notebook-driven work. Warehouse = full T-SQL, good for
  BI-style structured analytics. Pick based on what the agent needs to query, not habit.
- **Real-Time Intelligence**: streaming ingestion + KQL querying for event/telemetry data
  — relevant if your capstone needs "what happened in the last N minutes" style queries.
- **Fabric Data Agents**: a conversational layer over Fabric data — takes natural language,
  grounds it against your Lakehouse/Warehouse schema, returns an answer (often via
  generated SQL/KQL under the hood). This is the Week 4 equivalent of Week 3's RAG, but
  for structured data instead of documents.
- **Fabric IQ**: adds an explicit semantic layer/ontology on top (business terms → schema
  mapping) so agents reason in business language ("revenue", "churn") instead of raw
  column names — this is what makes Fabric Data Agents reliable at enterprise scale.

## How this connects to earlier weeks

Week 2's Agent Framework agent + Week 3's Foundry IQ knowledge base + Week 4's Fabric
Data Agent are the three "grounding" tools an agent can reach for: unstructured docs
(Search/Foundry IQ), structured business data (Fabric), and tool actions (MCP). The
capstone combines all three.

## Important nuances

- Don't let the agent see raw table names/columns without a semantic layer if you're
  going for the Fabric IQ deliverable — that's the whole point of Priority 3 status
  (emerging tech) vs. plain Fabric Data Agents (Priority 2).
- Conversational Analytics against a Data Agent is still one query → one answer per turn;
  design your test questions to check it handles ambiguity/follow-ups reasonably, don't
  assume perfect multi-turn grounding out of the box.

## Deliverable checklist for Week 4

- [ ] AI Agent connected to Fabric Data (real Lakehouse/Warehouse, not mock data)
- [ ] Fabric Data Agent POC (natural language → correct grounded answer, a few test Qs)

## Resources
- https://learn.microsoft.com/fabric/
- https://learn.microsoft.com/fabric/data-science/concept-data-agent
- https://learn.microsoft.com/fabric/iq/overview
