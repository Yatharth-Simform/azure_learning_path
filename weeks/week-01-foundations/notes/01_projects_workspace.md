# Projects and Workspaces (Project – Hub – Workspace)

> Note: Microsoft rebranded **Azure AI Foundry → Microsoft Foundry** in 2026. There are
> now two coexisting portal experiences — **Foundry (New)** and **Foundry (Classic)** —
> with genuinely different project models. Know both; assume New unless told otherwise.

## Core Concept

A **project** is your working unit — where you deploy models, build agents, run evals,
store agent threads. What a project sits *inside of* differs by experience:

- **Foundry (New):** Project sits directly under a single unified **Foundry resource**.
  No hub required.
- **Foundry (Classic):** Project sits inside a **Hub**, which is itself an Azure ML
  workspace (`kind: hub`). Hub = shared governance/compute layer; Project = isolated
  workspace within it.

## Key Details

| | Foundry (New) | Foundry (Classic) |
|---|---|---|
| Top-level resource | Single **Foundry resource** (Cognitive Services-based) | **Hub** (Azure ML workspace, `kind: hub`) |
| Project | Created directly under the Foundry resource | Created under a Hub (`kind: project`, needs `--hub-id`) |
| Governance (RBAC, networking, policy) | Unified at the Foundry resource level | Split — Hub owns governance, Classic Foundry projects layer on top, causing overlap/confusion |
| Dependent resources (Storage, Key Vault) | Set up once per Foundry resource | Set up once per Hub, shared by all its projects |
| Best for | Building agents, using models, most new work | Fine-tuning, Prompt Flow, managed compute for open-source models — features not yet in New |
| Status | Where new investment is going | Legacy / bridge, no clear long-term roadmap |

## How It Works

**Foundry (New):**
1. Create one **Foundry resource** in a resource group (`allowProjectManagement: true` is
   the property that unlocks the new agent-first portal instead of the old ML workspace model).
2. Create one or more **Projects** under it — each project is an isolated container for
   access management, data, integrations, testing, deployment, monitoring.
3. Connect via the unified SDK (`azure-ai-projects` v2.x, single project client) instead
   of juggling separate Azure OpenAI / Azure AI Services packages.

**Foundry (Classic, hub-based):**
```bash
# 1. Create the hub (shared layer)
az ml workspace create --kind hub --name my-ai-hub \
  --resource-group my-rg --location eastus

# 2. Create a project inside that hub
az ml workspace create --kind project --hub-id <hub-resource-id> \
  --name my-project --resource-group my-rg --location eastus
```
- Hub owns: compute/quota (shared across its projects), connections (to Azure OpenAI,
  storage, etc.), and any policy applied at hub scope cascades to all child projects.
- Project owns: the actual build — deployments, playground sessions, prompt flow runs
  scoped to that project.

## Important Nuances

- **Don't default to Hub out of old habit/tutorials** — most content written before 2026
  describes the hub-first model. For new work, use a **Foundry (New) project** unless you
  specifically need a Classic-only feature (Prompt Flow, fine-tuning, managed compute for
  open-weight models, Hugging Face model support).
- **Migration path exists**: an existing Azure OpenAI resource can be upgraded in place to
  a Foundry resource, keeping the same endpoint/API keys — useful if you already have
  Week 1 lab resources under plain Azure OpenAI.
- **Terminology overlap is real and intentional-ish**: "Azure AI Foundry," "Microsoft
  Foundry," "AI Hub," "hub-based project," and "Foundry project" all appear in current
  docs referring to different things — always check whether a doc page is scoped
  `classic` or not (URLs often have `?view=foundry-classic`).
- **One hub → many projects** in Classic: this is the main reason hubs exist at all —
  shared compute/connections/policy so you don't reprovision Storage + Key Vault per project.
  In New, this sharing happens at the Foundry-resource level instead, which is simpler but
  less separately governable per team if you need hard isolation.

## Sources
- https://learn.microsoft.com/en-us/azure/foundry/what-is-foundry
- https://learn.microsoft.com/en-us/azure/foundry-classic/concepts/ai-resources