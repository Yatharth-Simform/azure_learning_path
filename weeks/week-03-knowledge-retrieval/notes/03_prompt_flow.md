# Prompt Flow

> ⚠️ **Retirement notice:** Prompt flow (in Microsoft Foundry & Azure ML) will be **retired
> on April 20, 2027** and is **no longer recommended for new development**. Microsoft's
> forward path is the **Microsoft Agent Framework** (see Week 2). Learn it for context,
> legacy maintenance, and migration — don't build net-new on it.

## Core Concept

**Prompt Flow** is a development tool that streamlines the full lifecycle of LLM-powered
apps — prototyping, experimenting, iterating, evaluating, deploying, and monitoring. You
build an **executable flow** as a **DAG (Directed Acyclic Graph)** of **nodes**, where each
node is a **tool** (an LLM call, a prompt template, or Python code) wired together so data
flows from inputs to outputs. Once deployed, a flow becomes an **API endpoint**.

It's a **hub-based (Classic) project** feature — it does **not** work in the new **Foundry
projects**. Also available standalone as an [open-source project](https://github.com/microsoft/promptflow)
with its own SDK and VS Code extension.

## Key Details

**Terminology (get these straight):**
| Term | Meaning |
|---|---|
| **Prompt flow** | The *feature* used to generate/customize/run a flow |
| **Flow** | An executable instruction set implementing the AI logic; saved as an asset; becomes an API once deployed |
| **Prompt** | The input package sent to the model = user input + system message + examples |
| **Node** | A single step in the flow — a configured tool with inputs/outputs |
| **Tool** | The fundamental building block; a simple executable unit with one function |

> Not all flows are prompt flows — prompt flow is *one way* to create a flow.

**Three flow types** (pick when starting a new flow, or use a gallery template):
| Type | Use for |
|---|---|
| **Standard flow** | General LLM app development; full range of built-in tools |
| **Chat flow** | Conversational apps — adds chat inputs/outputs + chat-history management |
| **Evaluation flow** | Takes *outputs of previous flow runs* as inputs and emits metrics to score performance |

**Core tools** (building blocks of nodes):
- **LLM tool** — call a model to generate/summarize text.
- **Prompt tool** — craft/template a prompt.
- **Python tool** — run arbitrary Python; integrate third-party APIs and OSS packages.
- Plus custom tools — package your own if the built-ins fall short.

## How It Works

The **flow development lifecycle** has four stages:

1. **Initialization** — identify the business use case, collect sample data, build a basic
   prompt, and develop a flow that extends it.
2. **Experimentation** — run the flow against sample data, evaluate prompt performance,
   iterate. Repeat until satisfied.
3. **Evaluation & refinement** — run against a *larger* dataset, assess effectiveness with
   evaluation flows, refine. Advance only when results meet criteria.
4. **Production** — optimize, **deploy as an Azure AI endpoint**, monitor in real time,
   collect usage data + feedback, and feed learnings back into earlier stages.

Authoring is done on a **visual DAG canvas** showing node connectivity and dependencies,
so you can see and navigate the whole workflow at a glance.

## Important Nuances

- **Variants for prompt tuning** — create multiple prompt **variants** on a node and compare
  their performance side by side; this is prompt flow's signature iteration mechanism.
- **Built-in evaluation flows** — quality/effectiveness assessment is first-class, not
  bolted on. Evaluation flows consume prior run outputs to produce metrics.
- **Batch runs** — run a flow over a whole dataset (not just a single input) for evaluation
  at scale.
- **Enterprise readiness** — team collaboration + version control, all-in-one dev→deploy→
  monitor platform, built on Azure's secure/scalable foundation.
- **Classic-only** — requires a hub-based project. Selecting prompt flow silently keeps you
  in the Foundry (Classic) experience; it's unavailable in new Foundry projects.
- **Retirement (April 20, 2027)** — runtime container images (`promptflow-runtime`,
  `promptflow-runtime-stable`, `promptflow-python`) no longer get updates (incl. security).
  Migrate deployments to **Microsoft Agent Framework** before the date.

## Deliverables

**Hands-on: build, evaluate, and deploy a Chat flow** (exercises every core concept — flow
types, DAG/nodes, tools, variants, evaluation flows, and endpoint deployment).

> Requires a **hub-based (Classic) project** in [Foundry (Classic)](https://ai.azure.com).
> Prompt flow is absent from new Foundry projects. Keep credentials in `.env`, never in the flow.

1. **Set up** — In a Classic project, open **Prompt flow → Create → Chat flow** (from a
   gallery template). Attach a **runtime** (automatic runtime is simplest) and add an
   **Azure OpenAI connection** so the LLM node can authenticate.
2. **Wire the DAG** — Inspect the auto-generated nodes: an **LLM tool** node fed by the chat
   input + `chat_history`. Add a **Prompt tool** node to templatize the system message, and a
   **Python tool** node that post-processes the model output (e.g., strip/normalize text).
   Confirm the DAG shows the input → prompt → LLM → python → output chain.
3. **Run interactively** — Use the built-in **Chat** panel to test multi-turn behavior and
   verify `chat_history` is threaded correctly.
4. **Create variants** — On the LLM node, add **2+ prompt variants** (e.g., terse vs.
   detailed system prompt, or two temperatures). This is the core prompt-tuning mechanism.
5. **Batch run + evaluate** — Prepare a small `.jsonl` dataset (question + expected answer),
   trigger a **batch run** across the variants, then attach a **built-in evaluation flow**
   (e.g., groundedness / relevance / similarity). Compare variant metrics side by side.
6. **Deploy** — Deploy the winning flow as an **Azure AI real-time endpoint**, then call it
   over REST/SDK with the key from `.env`. Confirm you get a response from the deployed API.
7. **(Stretch) Migration awareness** — Sketch how this flow maps onto the **Microsoft Agent
   Framework** (LLM node → agent, tools → function tools), since prompt flow retires 2027.

**Success criteria:** a deployed chat endpoint you can curl, backed by an evaluated flow
where you can point to which prompt variant scored best and why.

## Exam / Interview-Likely Points

- A flow is a **DAG of nodes**; each node runs a **tool** (LLM / Prompt / Python).
- **Three flow types**: Standard, Chat, Evaluation — know what each is for.
- **Variants** = the mechanism for comparing prompt versions.
- Lifecycle order: **Initialization → Experimentation → Evaluation & refinement → Production**.
- Prompt flow is a **hub-based (Classic)** feature; **not** for new Foundry projects.
- It's **deprecated** — the modern replacement is the **Microsoft Agent Framework**.
- A deployed flow becomes an **API / Azure AI endpoint**.

## Sources
- https://learn.microsoft.com/en-us/azure/foundry-classic/concepts/prompt-flow
- https://github.com/microsoft/promptflow
