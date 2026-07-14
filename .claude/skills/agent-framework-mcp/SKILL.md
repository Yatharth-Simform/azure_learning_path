---
name: agent-framework-mcp
description: Use whenever building agents with Microsoft Agent Framework, deploying via Foundry Agent Service, or integrating Model Context Protocol (MCP) servers/tools. Trigger for Week 2 labs, any tool-calling agent, multi-agent workflow, or MCP server integration work in this repo.
---

# Microsoft Agent Framework, Foundry Agent Service & MCP

## Core concepts

- **Agent Framework** is Microsoft's unification of Semantic Kernel + AutoGen patterns —
  think in terms of: an *agent* (LLM + instructions + tools), a *thread* (conversation
  state), and optionally an *orchestrator* for multi-agent patterns (sequential, group
  chat, hand-off).
- **Foundry Agent Service** is the *hosted* runtime for agents built this way — it manages
  the agent lifecycle (create → run → thread → messages) server-side, so you're not
  re-implementing conversation state and tool-call loops yourself.
- **MCP (Model Context Protocol)**: standardizes how an agent discovers and calls external
  tools/data sources over a consistent protocol (stdio or SSE/HTTP transport), instead of
  hand-rolling function-calling schemas per integration.

## How it fits together

```
User → Agent (Agent Framework) → Tool Calling → MCP Server → external system
                 │
                 └── Foundry Agent Service (hosting/lifecycle, if deployed)
```

## Patterns worth internalizing

- **Tool calling loop**: model emits a tool call → you execute it → you feed the tool
  result back as a message → model continues. Agent Framework abstracts this loop for you;
  know how to do it manually once so the abstraction isn't a black box.
- **Planning & execution**: for anything beyond single-tool-call, separate the "decide
  what to do" step from the "do it" step — makes debugging much easier than one giant
  agent loop.
- **Memory management**: short-term (thread history) vs long-term (a knowledge store /
  vector index) — don't conflate the two. Week 3's Foundry IQ work is the long-term half.

## MCP fundamentals

- An MCP *server* exposes tools/resources; an MCP *client* (your agent) discovers and
  calls them. Local dev usually uses stdio transport; production usually uses HTTP/SSE.
- Start simple: build or point at one MCP server with 1-2 tools before wiring up
  multi-server setups.
- Reference implementation and examples: https://github.com/microsoft/agent-framework

## Deliverable checklist for Week 2

- [ ] Tool-enabled Agent (at least one real external tool call, not a stub)
- [ ] Multi-Step Workflow Agent (plan → multiple tool calls → synthesized answer)

## Resources
- https://learn.microsoft.com/agent-framework/
- https://github.com/microsoft/agent-framework
- https://learn.microsoft.com/azure/foundry/agents/overview
- https://modelcontextprotocol.io
