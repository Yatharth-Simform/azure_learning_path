---
name: production-ai-ops
description: Use whenever working on observability (Azure Monitor, Application Insights, agent tracing), deployment (Azure Container Apps, AKS), integration (Event Grid, Service Bus), or responsible AI (security, governance, cost) for an AI agent. Trigger for Week 5 labs, capstone deployment work, or any "make this production ready" task in this repo.
---

# Production AI Engineering

## Core concepts

- **Observability**: for agents specifically, plain request logging isn't enough — you
  need *agent tracing* (which tool calls happened, in what order, with what args/results,
  and the reasoning/plan if the framework exposes it). Application Insights + Azure Monitor
  give you the metrics/logs layer; agent tracing gives you the "why did it do that" layer.
- **Evaluation pipelines**: don't just eval once at build time (Week 1 style) — wire
  evaluation into CI/deployment so regressions in groundedness/relevance are caught before
  they hit prod, same idea as unit tests but for LLM behavior.
- **Deployment**: Container Apps for the common case (HTTP-triggered agent service,
  scales to zero, simpler than AKS). Reach for AKS only if you need fine-grained
  orchestration control the Container Apps abstraction doesn't give you — know this
  tradeoff rather than defaulting to AKS out of familiarity.
- **Integration**: Event Grid for reactive/event-driven triggers (a file lands in Blob →
  trigger agent), Service Bus for reliable queued work (agent tasks that must not be
  dropped, need retry/dead-lettering).
- **Responsible AI**: security (Key Vault for secrets, managed identity over connection
  strings), governance (content filters, audit logs of agent actions), cost optimization
  (right-size the model per task — not everything needs the biggest model deployed).

## Minimum bar for "production ready" in this repo

- [ ] Secrets via Key Vault / managed identity, not hardcoded or in plain env files in git
- [ ] Agent tracing wired up (can answer "what tools did it call and why" after the fact)
- [ ] At least one automated eval check before/after a deploy
- [ ] Deployed via Container Apps (or AKS if justified) with a health check endpoint
- [ ] A monitoring dashboard showing at minimum: request volume, latency, error rate,
      and tool-call failure rate

## Deliverable checklist for Week 5

- [ ] Production-Ready Agent Deployment
- [ ] Monitoring Dashboard
- [ ] Operational Runbook (what to do when it breaks — who/what to check first)

## Resources
- https://learn.microsoft.com/azure/azure-monitor/
- https://learn.microsoft.com/azure/azure-monitor/app/app-insights-overview
- https://learn.microsoft.com/azure/container-apps/
- https://learn.microsoft.com/azure/aks/
