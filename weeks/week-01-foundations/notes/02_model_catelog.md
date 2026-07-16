# Model Catalog

## Core Concept

The **Model Catalog** is Foundry's single discovery + deployment hub for foundation
models — 11,000+ models as of mid-2026, spanning Microsoft, OpenAI, Anthropic, Meta,
Mistral, DeepSeek, xAI, Cohere, Hugging Face, NVIDIA, and more. You browse, compare
benchmarks, and deploy — all through the same interface and (mostly) the same inference
API, regardless of which provider built the model.

## Key Details

**Two catalog categories:**
| Category | What it means |
|---|---|
| **Models sold by Azure** | Microsoft is the direct vendor — deep Azure integration, enterprise SLA, unified billing |
| **Models from partners & community** | Third-party/research/community models — provider sets license + support terms, often via Azure Marketplace |

**Two primary deployment paths:**
| | Serverless (MaaS) | Managed Compute |
|---|---|---|
| Infra | Microsoft-hosted, no GPUs to manage | Dedicated VMs in your subscription |
| Billing | Pay-per-token (mostly) | Pay-per-compute-uptime (hourly) |
| Best for | OpenAI/Mistral/Cohere-style API consumption, variable load | Open-weight models (Llama, Phi, Mistral) you want to fine-tune or need VNet-isolated |
| Requires | A Foundry project | Sometimes a **hub-based (Classic) project** — check the model page |
| API | Same unified Foundry inference API either way | Same |

**Serverless has sub-types** (choose based on compliance/latency needs): Global Standard,
Global Provisioned, Global Batch, Data Zone Standard, Data Zone Provisioned, Data Zone
Batch, Standard (regional), Regional Provisioned, Developer.
- **Global** = Microsoft may process in any region. **Data Zone** = processed only within
  a named zone (US / EU / Asia Pacific) — pick this for data-residency requirements.
  **Standard** = pinned to one region.

**Model Router** (2026 addition): a single deployment endpoint that auto-selects the best
underlying model per-prompt — lets you optimize cost/quality without hardcoding model choice.

**Foundry Local**: on-device inference for disconnected/sovereign scenarios — same
OpenAI-compatible API, different endpoint, so code written for cloud Foundry runs
unchanged against a local model.

## How It Works

1. Open Model Catalog in the Foundry portal → filter by task (chat, embeddings,
   vision, etc.), provider, or deployment type.
2. Compare benchmark numbers and licensing directly in the catalog before committing.
3. Deploy:
   - **Serverless** → pick a deployment type (Global Standard is the default
     "just get started" choice) → get an endpoint immediately, billed per token.
   - **Managed Compute** → need VM quota in your subscription first; billed per VM-hour
     regardless of usage.
4. Call it through the **same Azure AI Model Inference API** — switching models later is
   changing a deployment-name string, not rewriting integration code.

## Important Nuances

- **Some models only deploy via a hub-based (Classic) project** — selecting them in the
  catalog silently drops you into the Foundry (Classic) portal experience. If you're
  building in Foundry (New) and a model you want isn't deployable, this is usually why.
- **Managed compute ≠ free just because you're not paying per-token** — VM billing runs
  whether or not you're sending requests. Don't leave a managed-compute deployment idle.
- **Marketplace surcharge**: partner/protected models on managed compute can carry an
  extra per-GPU-hour charge set by the publisher, on top of raw Azure VM cost — check
  the model page, not just general Azure VM pricing.
- **Content Safety is opt-in, not automatic**, for managed compute — you wire it in
  separately (Azure AI Content Safety service or the Prompt Flow Content Safety tool).
- **Anthropic's Claude is on Azure's marketplace listing** (per Azure's own product page)
  but was historically Bedrock-exclusive in comparisons — verify current availability by
  provider before assuming a specific model isn't there.

## Sources
- https://learn.microsoft.com/en-us/azure/foundry/concepts/foundry-models-overview
- https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-from-partners
- https://azure.microsoft.com/en-us/products/ai-foundry/models