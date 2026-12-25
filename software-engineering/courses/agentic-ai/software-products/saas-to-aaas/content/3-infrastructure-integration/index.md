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

### 3. AEO (AI Engine Optimization) & Agentic Discovery
*   **Concept**: Evolving from traditional SEO (ranking for human clicks) to making your product, pricing, APIs, and documentation legible, retrievable, and citable by AI answer engines (ChatGPT, Perplexity, Claude, Gemini) and autonomous research/buying agents.
*   **Technical Foundations**:
    - **Machine-Readable Surfaces**: Publishing `llms.txt` / `llms-full.txt`, supporting Markdown content negotiation (`Accept: text/markdown`), and embedding structured JSON-LD / Schema.org metadata.
    - **Crawler & Rendering Hygiene**: Avoiding JS-only rendering traps and configuring `robots.txt` / WAF rules to distinguish *model-training crawlers* from *live retrieval fetchers* so agents can still discover your product.
    - **Discovery-to-Action Bridge**: Pairing **AEO** (so agents discover and recommend your product) with **WebMCP / MCP** (so those same agents can act and transact on it), while tracking **Share of Model** / citation visibility.

### 4. Agent-to-Agent (A2A) Protocols
*   **Concept**: Standardizing how independent agents running on different servers negotiate, pass state, and exchange JSON messages to solve distributed problems.
*   **Best Practice**: Utilize structured JSON message envelopes containing message ID, sender ID, payload schemas, and session correlation IDs.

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
