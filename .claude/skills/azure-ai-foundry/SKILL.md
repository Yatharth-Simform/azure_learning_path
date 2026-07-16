---
name: azure-ai-foundry
description: Use whenever working with Azure AI Foundry (projects, workspaces, model catalog, prompt flow, evaluations) or Azure OpenAI (chat completions, function calling, embeddings, structured outputs). Trigger for Week 1 labs, any chatbot/prompt-evaluation deliverable, or general LLM fundamentals (prompting, tokens, context windows, RAG basics) done in this repo.
---

# Azure AI Foundry & Azure OpenAI

## Core concepts to anchor on

- **Project vs Workspace**: a Foundry *project* is the working unit (connections, deployments,
  evaluations); a *hub/workspace* can back multiple projects and holds shared connections
  (storage, key vault, compute).
- **Model Catalog**: where you pick a deployable model (OpenAI models, Microsoft models,
  open-source via Model-as-a-Service or managed compute). Deployment type (standard,
  provisioned throughput) affects cost/latency — check this before benchmarking anything.
- **Prompt Flow**: the visual/YAML DAG tool for chaining prompts + Python nodes + evaluators.
  Good for anything with more than one LLM call or that needs repeatable evaluation.
- **Evaluations**: built-in metrics (groundedness, relevance, coherence, fluency, similarity)
  plus custom evaluators. Always wire up at least groundedness + relevance for any RAG lab.
- **Safety and Governance**: the guardrail + control layer around every deployment —
  **Azure AI Content Safety** filters (hate/violence/sexual/self-harm, jailbreak &
  prompt-injection detection, protected-material checks) applied per-deployment; **Responsible
  AI** evaluators (groundedness, protected material, indirect-attack) for pre-deployment
  risk checks; and platform governance via **Microsoft Entra RBAC**, managed identities,
  Key Vault-backed connections, private networking, and Azure Monitor/audit logging. Treat
  it as a first-class design concern, not an afterthought.

## Azure OpenAI SDK patterns (Python)

Use the `openai` package with Azure config, not a separate "azure-openai" package:

```python
from openai import AzureOpenAI
import os

client = AzureOpenAI(
    azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    api_version="2024-10-21",  # check Foundry portal for current GA version at build time
)

response = client.chat.completions.create(
    model=os.environ["AZURE_OPENAI_DEPLOYMENT"],  # deployment name, NOT model name
    messages=[{"role": "user", "content": "..."}],
    tools=[...],          # function calling
    response_format={"type": "json_schema", "json_schema": {...}},  # structured outputs
)
```

Common gotcha: `model=` takes your **deployment name** in Azure, not the base model name
like `gpt-4o` — this trips people up coming from plain OpenAI SDK usage.

## Important nuances

- Structured outputs (`json_schema` mode) beats "please return JSON" prompting — use it
  whenever the deliverable needs parseable output (this matters a lot once you get to
  Agent Framework in Week 2, which expects structured tool args).
- Embeddings: `text-embedding-3-large`/`small` — decide dimensionality up front, it's
  baked into any vector index you build in Week 3.
- Safety/governance: content filters are on by default per-deployment; know how to read
  a filtered response (`finish_reason: "content_filter"`) rather than treating it as a bug.

## Deliverable checklist for Week 1

- [ ] NL - SQL Bot using Azure OpenAI Structured Output
- [ ] Prompt Evaluation Exercise (at least 2 prompt variants scored on the same eval set)

## Resources
- https://learn.microsoft.com/en-us/training/azure/ai-foundry
- https://learn.microsoft.com/azure/ai-services/openai/
