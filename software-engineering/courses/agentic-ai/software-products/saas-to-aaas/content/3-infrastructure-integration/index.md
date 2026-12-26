# Chapter 3: Infrastructure & Integration

This chapter covers the technical plumbing of agentic platforms: standardizing tool interfaces, proxying LLM requests, exposing company APIs, and handling rate limit constraints.

---

## 🔑 Core Lessons & Topics

### 1. Model Context Protocol (MCP) & Async Extensions
*   **Concept**: An open standard created by Anthropic that defines how LLM clients connect to local or remote servers hosting data sources and tools.
*   **Best Practice**: Build MCP servers to cleanly separate your tool implementation (e.g. database query executions) from your AI orchestrator client.
*   **MCP Tasks (`io.modelcontextprotocol/tasks`)**: A *call-now, fetch-later* extension for long-running operations (CI pipelines, batch jobs, HITL approvals). Instead of blocking and timing out, servers return a durable `taskId` handle that progresses through explicit states (`working`, `input_required`, `completed`, `failed`, `cancelled`) with polling (`tasks/get`) and mid-flight client inputs (`tasks/update`).
*   **MCP Events (`io.modelcontextprotocol/events`)**: A *server-initiated subscription & callback* extension that lets upstream systems proactively notify and wake up agents on external triggers (incidents, repo pushes, incoming messages) instead of relying on manual polling.

### 2. WebMCP (Client-Side Browser Tools)
*   **Concept**: A W3C browser standard that lets web pages act as client-side MCP servers—exposing structured, callable actions directly to browser-native or extension-based AI agents instead of relying on brittle DOM scraping or screenshot automation.
*   **Core Patterns**:
    - **Imperative JS API**: Registering dynamic page tools via `navigator.modelContext.registerTool(...)` with JSON Schemas and async callbacks in SPAs.
    - **Declarative HTML API**: Annotating standard `<form>` elements (`toolname`, `tooldescription`) so browsers automatically expose form actions as agent tools.
*   **Best Practice**: Use WebMCP when the agent operates alongside a logged-in user in the browser (inheriting cookies, session state, and permissions automatically), and reserve Backend MCP servers for headless, background, or server-to-server agent workflows.

### 3. AEO vs. AX (AI Engine Optimization & Agent Experience)
*   **The New SEO vs. UX/DX**:
    - **AEO (AI Engine Optimization — Discovery)**: Making your product, pricing, APIs, and documentation legible, retrievable, and citable by AI answer engines (ChatGPT, Perplexity, Claude, Gemini) and autonomous agents.
    - **AX (Agent Experience — Usability & Execution)**: Designing how reliably, cheaply, and deterministically an AI agent can authenticate, operate, recover from errors, and complete tasks once it arrives. *Great AEO with poor AX means agents find your product, hit friction, and immediately route the user to a competitor.*
*   **AEO — Machine-Readable Discovery Manifests**:
    - **`llms.txt` / `llms-full.txt`**: Concise, Markdown-formatted site/docs indexes curated specifically for LLM ingestion.
    - **`JSON-LD` / Schema.org**: Embedded structured entities (products, pricing, FAQs, APIs) for deterministic semantic extraction.
    - **`/.well-known/ai-catalog.json`**: Domain-level inventory listing the MCP servers, A2A cards, APIs, and skills a service exposes.
    - **`/.well-known/ard.json` (Agentic Resource Discovery)**: Search-ready manifest (`representativeQueries`) enabling agent harnesses to discover and load tools dynamically via progressive disclosure.
    - **Crawler & Rendering Hygiene**: Supporting Markdown content negotiation (`Accept: text/markdown`), avoiding JS-only rendering traps, distinguishing *model-training crawlers* from *live retrieval fetchers* in `robots.txt` / WAFs, and tracking **Share of Model**.
*   **AX — Designing Frictionless Agent Surfaces**:
    - **`/.well-known/poppy.json` (Personal Agent Protocol)** & **`auth.md`**: Declaring OAuth issuers, permitted scopes, safety/reversibility hints, and clean machine-readable auth handshakes without CAPTCHAs or human-only login walls.
    - **Agent-Ergonomic Interfaces**: Clean MCP/WebMCP/OpenAPI schemas, `--json` CLI outputs, low-token concise responses (no noisy HTML dumps), idempotency keys, dry-run/preview modes, and **actionable error messages** that tell the agent exactly how to self-correct.

### 4. Open Agent Interoperability: NLWeb, A2A & `auth.md`
*   **NLWeb (Natural Language Web)**: Open protocol (introduced by Microsoft) turning any website into a conversational, queryable `/ask` endpoint (and MCP server) backed by Schema.org structured data so agents can query sites in natural language and receive structured JSON.
*   **Agent-to-Agent (A2A) Protocols**: Standardizing how independent agents across different servers discover each other (Agent Cards), negotiate tasks, pass state, and exchange structured JSON envelopes with correlation IDs.
*   **`auth.md`**: Standardized machine- and human-readable authentication guide accompanying agent manifests—documenting OAuth flows, token acquisition, scopes, and API key handshakes so agents can authenticate cleanly without brittle trial-and-error.

### 5. Company API Integration
*   **Concept**: Exposing internal enterprise systems (ERPs, CRMs, microservices) safely to agents.
*   **Best Practice**: Wrap REST, GraphQL, or gRPC endpoints in tool definition schemas (such as OpenAPI specifications). Enforce strict parameter validation before the tool logic runs to block malicious/corrupted agent inputs.

### 6. LLM Gateways (e.g., LiteLLM)
*   **Concept**: A centralized proxy server that sits between your applications and LLM providers.
*   **Benefits**:
    - Standardizes all models (OpenAI, Anthropic, Cohere, local Llama) into a single API format.
    - Implements automated failover, request retries, and round-robin load-balancing.
    - Caches redundant requests to reduce API latency and cost.

### 7. API Rate Limiting
*   **Downstream Limits**: Implementing token-bucket or sliding-window rate limiters to control how fast agents call external tools, preventing them from spamming and exhausting external APIs.
*   **Upstream Limits**: Handling LLM API rate limits (TPM/RPM limits) gracefully at the gateway level, queuing agent requests when limits are breached.

---

## 🛠️ Chapter Exercise
*   **Activity**: Design an OpenAPI JSON schema for a simple internal API (e.g., retrieving customer account balances) that an LLM gateway can parse and expose to a developer agent.
