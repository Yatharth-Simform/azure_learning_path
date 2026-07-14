# Azure AI Learning Path — Hands-On Repo

5-week onboarding: Microsoft Agent Framework, Azure AI Foundry & Microsoft Fabric.
Source plan: internal SharePoint page "Azure AI Learning Path" (Akash Senta).

## Goal

By the end: build AI agents (Microsoft Agent Framework), develop/evaluate solutions in
Azure AI Foundry, implement RAG + agentic retrieval, integrate enterprise data via
Microsoft Fabric, understand Foundry IQ / Fabric IQ, and deploy/monitor production AI systems.

## Structure

```
azure-ai-learning-path/
├── .claude/skills/            # Claude Code project skills (auto-loaded when relevant)
│   ├── azure-ai-foundry/
│   ├── agent-framework-mcp/
│   ├── ai-search-foundry-iq/
│   ├── microsoft-fabric/
│   └── production-ai-ops/
├── weeks/
│   ├── week-01-foundations/       # Azure AI Foundry, Azure OpenAI, core LLM concepts
│   ├── week-02-agent-engineering/ # Agent Framework, Foundry Agent Service, MCP
│   ├── week-03-knowledge-retrieval/ # Azure AI Search, Foundry IQ
│   ├── week-04-enterprise-fabric/ # Microsoft Fabric, Fabric Data Agents, Fabric IQ
│   └── week-05-production-ai/     # Observability, deployment, responsible AI
├── capstone/                   # Enterprise Knowledge Agent (final project)
├── resources/                  # Curated links, cheat sheets
└── progress/                   # Tracker + exam/interview-style notes
```

Each week folder has the same three subfolders:
- `notes/` — your own write-up per topic (use the 5-part format: Core Concept, Key
  Details, How It Works, Important Nuances, Exam/Interview-Likely Points)
- `labs/` — actual hands-on code/notebooks/configs for that week
- `deliverables/` — the finished artifact(s) called out in the learning path
  (e.g. Week 1 = chatbot + prompt eval exercise)

## Workflow per week

1. Skim the resources linked in `resources/links.md` for that week's topics.
2. Do the hands-on lab(s) in `weeks/weekXX/labs/`.
3. Write notes as you go in `weeks/weekXX/notes/`.
4. Ship the deliverable into `weeks/weekXX/deliverables/`.
5. Check items off in `progress/tracker.md`.

## Using Claude Code here

This repo has project-level skills under `.claude/skills/` — one per major domain in the
learning path (Foundry, Agent Framework/MCP, Search/Foundry IQ, Fabric, Production ops).
Claude Code will pull in the relevant skill automatically based on what you're working on,
so you get consistent, accurate scaffolding instead of generic boilerplate. See
`CLAUDE.md` at repo root for how Claude Code should behave in this repo generally.
