# CLAUDE.md — Azure AI Learning Path Repo

## What this repo is

A personal hands-on learning repo for a 5-week Azure AI / Agentic engineering onboarding
(Microsoft Agent Framework, Azure AI Foundry, Azure AI Search, Foundry IQ, Microsoft Fabric,
production AI ops). See root `README.md` for the full structure and `progress/tracker.md`
for current status.

## How to help in this repo

- Default to hands-on: when I say "let's do week X", scaffold a minimal runnable example
  in `weeks/weekXX/labs/` first, then explain it — don't just lecture.
- Prefer Python for Azure OpenAI / Agent Framework / Foundry SDK work unless I say otherwise.
- Keep secrets out of code. Use `.env` (gitignored) + `os.environ` / `python-dotenv`.
  Never hardcode API keys, endpoints with embedded keys, or connection strings.
- After finishing a lab, remind me to:
  1. Move the finished artifact into the matching `deliverables/` folder
  2. Add a short write-up in `notes/` using the 5-part format (Core Concept, Key Details,
     How It Works, Important Nuances, Exam/Interview-Likely Points)
  3. Check the item off in `progress/tracker.md`
- **Every note `.md` I ask you to generate must include a `## Deliverables` section**: a
  concrete, runnable hands-on exercise on that service, designed so that completing it
  teaches all the major core concepts covered in the note. Give it as ordered steps with a
  clear end goal / success criteria, name the SDK/portal/CLI path, and keep secrets in
  `.env`. Put it near the end of the doc (before Exam/Interview points or Sources).
- When a task clearly matches one of the domains below, consult that skill under
  `.claude/skills/` for conventions and gotchas before writing code:
  - Azure AI Foundry / Azure OpenAI → `azure-ai-foundry`
  - Agent building, tool calling, MCP servers → `agent-framework-mcp`
  - Vector/hybrid search, RAG, Foundry IQ knowledge bases → `ai-search-foundry-iq`
  - OneLake, Lakehouse, Fabric Data Agents, Fabric IQ → `microsoft-fabric`
  - Monitoring, deployment (Container Apps/AKS), governance → `production-ai-ops`

## Conventions

- Each week: `notes/`, `labs/`, `deliverables/` — don't invent new top-level folders per
  week; put new topics as subfolders inside the existing three.
- Lab code should run standalone (`python weeks/week-01-foundations/labs/xyz.py`) with a
  `requirements.txt` alongside it if it needs extra packages.
- Commit messages: `week-01: <what>`, `week-02: <what>`, etc., so history maps to the plan.
