# Master Course Curriculum: The Modern Software Architect

> **Sub-title**: *From Clean Architecture & Systems Design to Agentic AI & The AI-Native SDLC*  
> **Course Format**: Comprehensive Masterclass (Self-Paced Video / Cohort / In-Person Bootcamp)  
> **Track**: Software Engineering (Track A - Authority)

---

## 🎯 Course Overview & Vision

Modern software engineering is undergoing the largest architectural shift since the invention of the internet. Developers can no longer afford to merely type syntax or work in isolated code silos. 

This master curriculum connects the two most critical dimensions of modern software development:
1. **Classical Software Architecture**: Clean Architecture, Domain-Driven Design (DDD), Microservices, and Systems Design—the foundational patterns required to build modular, decoupled, and maintainable systems.
2. **The Agentic & AI-Native Paradigm**: Spec-driven engineering, Model Context Protocol (MCP), ReAct loops, multi-agent orchestration (LangGraph, CrewAI), self-healing test pipelines, and transforming SaaS products into autonomous "Agents-as-a-Service" (AaaS).

Without sound architectural boundaries, AI coding agents generate unmaintainable legacy code at exponential speeds. This course teaches how to architect robust software systems designed from day one to be developed, operated, and scaled alongside autonomous AI agents.

---

## 👥 Target Audience & Prerequisites

* **Target Audience**:
  * **Software Engineers & Senior Developers** transitioning from manual coding to system architecture and agent orchestration.
  * **Tech Leads & Software Architects** establishing development standards, developer tooling, and AI-native pipelines.
  * **Founders & Technical Product Managers** building next-generation agentic platforms (AaaS) and AI-augmented software products.
  * **Investors (VCs, Angels & Technical Diligence Partners)** evaluating AI startup architectures, tokenomics, defensibility moats, and enterprise readiness.
* **Prerequisites**:
  * Solid working knowledge of at least one backend or full-stack language (Python, TypeScript/JavaScript, Go, Java, or C#).
  * Fundamental understanding of web architecture, databases, and Git.

---

## 🗺️ Curriculum Structure Overview

```mermaid
graph TD
    classDef arch fill:#3b82f6,stroke:#1d4ed8,color:#fff,stroke-width:2px;
    classDef dist fill:#0284c7,stroke:#0369a1,color:#fff,stroke-width:2px;
    classDef sdlc fill:#10b981,stroke:#047857,color:#fff,stroke-width:2px;
    classDef agent fill:#8b5cf6,stroke:#6d28d9,color:#fff,stroke-width:2px;
    classDef ops fill:#f59e0b,stroke:#b45309,color:#fff,stroke-width:2px;
    classDef inv fill:#0f766e,stroke:#115e59,color:#fff,stroke-width:2px;
    classDef cap fill:#ef4444,stroke:#b91c1c,color:#fff,stroke-width:2px;
    classDef bonus fill:#d97706,stroke:#92400e,color:#fff,stroke-width:2px;

    P1["Part 1: Clean Code & Architecture"]:::arch --> P2["Part 2: Distributed Systems & Scale"]:::dist
    P2 --> P3["Part 3: The AI-Native SDLC"]:::sdlc
    P3 --> P4["Part 4: Core Agentic AI Engineering"]:::agent
    P4 --> P5["Part 5: Multi-Agent Systems & AaaS"]:::agent
    P5 --> P6["Part 6: Production AgentOps & Security"]:::ops
    P6 --> P7["Part 7: AI Technical Due Diligence & Investment Strategy"]:::inv
    P7 --> P8["Part 8: Master Capstone Project"]:::cap
    P8 -.-> B1["Bonus: Production Secrets & Optimisations"]:::bonus
```

---

## 📚 Detailed Syllabus

### 🏛️ Part 1: Clean Code & Architectural Foundations
*Building modular, decoupled, and testable domain logic that humans and AI agents can navigate seamlessly.*

#### Section 1: Course Orientation & The Modern Engineering Landscape
* **1.1 The Shift**: From Monoliths to Microservices to Agentic Workflows.
* **1.2 Why Architecture Matters More Than Ever**: How spaghetti code degrades AI coding agent performance.
* **1.3 Environment Setup**: Tooling, IDEs (Cursor/Windsurf), linting, and project conventions.

#### Section 2: Clean & Hexagonal Architecture
* **2.1 The SOLID Principles**: Practical modern interpretation without dogma.
* **2.2 The Dependency Inversion Principle**: Structuring concentric architectural circles.
* **2.3 Core Domain vs. Infrastructure**: Entities, Use Cases, Interface Adapters, and Framework drivers.
* **2.4 Ports & Adapters Pattern**: Implementing dynamic dependency injection and decoupling databases/frameworks.
* **2.5 Automated Verification**: Writing pure unit tests for domain logic without mocks or live databases.

#### Section 3: Strategic & Tactical Domain-Driven Design (DDD)
* **3.1 Ubiquitous Language**: Bridging business domain models, technical code, and prompt contexts.
* **3.2 Bounded Contexts & Context Mapping**: Shared Kernels, Customer-Supplier, and Anti-Corruption Layers (ACL).
* **3.3 Tactical Building Blocks**: Entities, Value Objects, and Aggregate Roots.
* **3.4 Domain Events**: Decoupling side effects and state transitions across domain boundaries.
* **3.5 Introduction to Event Sourcing & CQRS**: Segregating read and write models for high throughput.

---

### 🌐 Part 2: Distributed Systems, APIs & Scalability
*Connecting microservices and scaling systems for high reliability.*

#### Section 4: API-First Delivery & Integration Standards
* **4.1 Contract-First Development**: Designing OpenAPI / Swagger specifications before writing code.
* **4.2 Protocol Trade-offs**: REST vs. gRPC vs. GraphQL for internal and external communication.
* **4.3 Resilient API Gateways**: Rate limiting, authentication boundaries, and backward compatibility.

#### Section 5: Microservices Architecture
* **5.1 Deconstructing the Monolith**: Applying the Strangler Fig Pattern in practice.
* **5.2 The Database-per-Service Pattern**: Managing data isolation without distributed deadlocks.
* **5.3 Asynchronous Event Choreography**: Event brokers (Kafka / RabbitMQ) vs. synchronous HTTP.
* **5.4 Distributed Transactions**: Implementing the Saga Pattern (Choreography vs. Orchestration) with compensating transactions.
* **5.5 Resiliency & Distributed Tracing**: Circuit Breakers, Bulkheads, OpenTelemetry, and Jaeger.

#### Section 6: High-Scale Systems Design
* **6.1 Scaling Paradigms**: Vertical vs. Horizontal scaling and Layer 4/Layer 7 Load Balancing.
* **6.2 Multi-Tier Caching**: Browser, CDN, Redis/Memcached, write-through vs. read-through patterns.
* **6.3 Distributed Data Stores**: SQL vs. NoSQL, horizontal database sharding, and consistent hashing.
* **6.4 CAP & PACELC Theorems**: Practical tradeoffs between Consistency, Availability, and Latency.
* **6.5 Backpressure & Rate Limiting**: Token Bucket, Leaky Bucket, and Sliding Window algorithms.

---

### ⚡ Part 3: The AI-Native SDLC (Modern Developer Workflows)
*How high-velocity engineers design, build, and verify software using autonomous tools.*

#### Section 7: The Shift from Syntax to Architecture
* **7.1 Deconstructing SDLC Bottlenecks**: Why typing syntax is no longer the rate-limiting step.
* **7.2 The AI Developer Toolbelt**: Cursor, Windsurf, Copilots, custom CLI skills, and IDE rules.
* **7.3 Codebase Ergonomics for AI**: Repository maps, documentation conventions, and `.cursorrules` configuration.

#### Section 8: Spec-Driven Development & Prompt Architecture
* **8.1 Writing Specs Over Tickets**: Creating Markdown blueprints and executable feature specifications.
* **8.2 Guiding Multi-File Implementations**: Managing agent context windows across large codebases.
* **8.3 The Compiler Feedback Loop**: Feeding type-checker and linter outputs back into agent context.

#### Section 9: Automated Verification & Self-Healing CI/CD
* **9.1 Strict Type Systems as Agent Guardrails**: Using compilers to validate agent logic deterministically.
* **9.2 Self-Healing Test Loops**: Configuring autonomous agents to fix failing test suites until green.
* **9.3 Continuous Verification**: Automated AI code review bots and pull request validation pipelines.

#### Section 10: The AI Software Factory (Headless & Autonomous Delivery)
* **10.1 Beyond the IDE**: Shifting from interactive developer copilots to asynchronous, issue-to-PR assembly lines.
* **10.2 Light Factory vs. Dark Factory**: Choosing between human-gated enterprise pipelines and lights-out autonomous delivery.
* **10.3 Holdout Verification & Structural Backpressure**: Hidden E2E scenario suites, digital twin mocks, and automated policy gates.
* **10.4 Factory Governance & Comprehension Debt**: Agent/MCP permission registries, execution recordings over diffs, and preventing silent architectural decay.

---

### 🧠 Part 4: Core Agentic AI Engineering
*Engineering single autonomous agents that reason, plan, and execute multi-step tasks.*

#### Section 11: Foundations of Autonomous Agents
* **11.1 Anatomy of an Agent**: Perception, reasoning, planning, memory, and tool actuation.
* **11.2 The ReAct Loop**: Step-by-step trace of Reasoning + Action execution.
* **11.3 Function Calling & Tool Binding**: Validating schemas and handling dynamic tool invocations.
* **11.4 Structured Outputs & Logit-Based Constrained Decoding**: Prompting + retry vs. logit-masking grammars (FSM/CFG, XGrammar, Outlines, GBNF, native JSON Schema modes) to guarantee valid machine-readable outputs.

#### Section 12: Harness Engineering: Designing the Agent Runtime & Environment
* **12.1 The Model vs. The Harness**: Why agent reliability is an environment problem, not just a model problem.
* **12.2 Context Engineering & Compaction**: Progressive disclosure, context budgets, and preventing context rot.
* **12.3 Execution Loops & Control Flow**: Step/cost budgets, timeouts, planning artifacts, and termination criteria.
* **12.4 Tool Scaffolding & Sandboxing**: Least-privilege permissions, ephemeral sandboxes, and agent-ergonomic tool errors.
* **12.5 Deterministic Feedback & Replay Harnesses**: Enforcing invariants with schemas/linters/verifiers and replaying trajectories in CI.

#### Section 13: Agent Protocols, Discovery & Interoperability (MCP, WebMCP, NLWeb, A2A)
* **13.1 Understanding MCP**: The open standard for connecting AI models to tools and context.
* **13.2 MCP Topology**: Clients, Hosts, and Servers explained.
* **13.3 Building Custom MCP Servers**: Exposing internal databases, APIs, and file systems safely to agents.
* **13.4 WebMCP: Client-Side Browser Tools & Frontend Agent Integration**: Turning web apps into in-session MCP servers via `navigator.modelContext.registerTool` (Imperative JS API) and Declarative HTML form attributes—eliminating brittle DOM scraping while inheriting browser auth/session state.
* **13.5 Asynchronous MCP Extensions: MCP Tasks & MCP Events**: Solving long-running tool calls with **MCP Tasks** (`io.modelcontextprotocol/tasks` — durable task handles, state machines, `tasks/get`, mid-flight `input_required` / `tasks/update`) and proactive agent wakeups with **MCP Events** (`io.modelcontextprotocol/events` — server-initiated subscriptions and callbacks).
* **13.6 Open Web Interoperability: NLWeb, A2A & `auth.md`**: Turning websites into conversational `/ask` + MCP endpoints (**NLWeb**), cross-server agent discovery & task handoffs (**A2A**), and standardized machine-readable authentication/OAuth handshakes (**`auth.md`**).

#### Section 14: Memory & State Systems
* **14.1 Context Windows vs. Persistent Memory**: Ephemeral conversation state vs. episodic and semantic storage.
* **14.2 Multi-Tenant Data Isolation**: Securing agent memory across enterprise customer boundaries.
* **14.3 Knowledge Retrieval**: Comparing standard Vector RAG with GraphRAG and Hybrid Search.

---

### 🤝 Part 5: Multi-Agent Systems, Agentic UI & Commerce (SaaS to AaaS)
*Orchestrating agent teams, rendering interactive agentic frontends, and enabling autonomous commerce.*

#### Section 15: Multi-Agent Orchestration Frameworks
* **15.1 Topologies**: Hierarchical orchestrators vs. peer-to-peer collaborative agent networks.
* **15.2 State Machines with LangGraph**: Cyclic graphs, persistence, and checkpointing.
* **15.3 Role-Based Multi-Agent Teams with CrewAI**: Defining goals, backstories, and task delegations.
* **15.4 Human-in-the-Loop (HITL)**: Approval gates, confidence thresholds, and break-glass workflows.

#### Section 16: Transforming SaaS into AaaS (Agents as a Service)
* **16.1 The Business Model Shift**: Moving from manual UI dashboards to autonomous background outcomes.
* **16.2 LLM Gateway Infrastructure**: Implementing LiteLLM, fallback routing, and token load balancing.
* **16.3 Streaming & Asynchronous Queues**: Managing long-running agent workflows with Celery/Temporal/BullMQ.
* **16.4 AEO vs. AX (AI Engine Optimization & Agent Experience)**: The new SEO vs. UX/DX—pairing **AEO** (making products discoverable and citable via `llms.txt`, `JSON-LD` / Schema.org, `/.well-known/ai-catalog.json`, `/.well-known/ard.json`, crawler hygiene, and Share of Model tracking) with **AX** (making products frictionless, low-token, and deterministic for agents to operate via `poppy.json`, `auth.md`, WebMCP/MCP, `--json` CLIs, actionable error messages, idempotency, and dry-run modes).

#### Section 17: Agentic Frontend & Generative UI Protocols
* **17.1 Beyond the Chat Wall**: Separating the **Transport Layer** (event/state streaming) from the **UI Generation Format** (declarative blueprints vs. sandboxed bundles).
* **17.2 [AG-UI](https://docs.ag-ui.com/introduction) (Agent-User Interaction Protocol)**: Event-based bi-directional transport (SSE/WebSockets) for streaming tokens, tool lifecycles, and shared state into custom frontend apps you own.
* **17.3 MCP Apps *(SEP-1865)***: Returning interactive HTML5/JS UI bundles from MCP tools inside sandboxed `iframe` containers (`postMessage`) across universal hosts (Claude, ChatGPT, IDEs).
* **17.4 [A2UI](https://a2ui.org/) (Agent-to-User Interface)**: Declarative, native-first JSON UI blueprints (no executable code over the wire) rendered directly through your native React, Angular, Flutter, or SwiftUI design system.
* **17.5 [OpenUI](https://www.openui.com/)**: Open-source generative UI component schemas and client runtimes for safe, dynamic layout rendering.

#### Section 18: Agentic Commerce & Machine Payments
* **18.1 The 3-Layer Agentic Commerce Stack**: Why human checkout pages fail for agents—separating Commerce Lifecycle, Authorization/Mandates, and Machine Settlement.
* **18.2 Commerce Lifecycle — ACP & UCP**: **ACP (Agentic Commerce Protocol)** (OpenAI + Stripe checkout-centric sessions & feeds) vs. **UCP (Universal Commerce Protocol)** (Google + Shopify full-lifecycle discovery, OAuth linking, checkout, and order management).
* **18.3 Authorization & Trust — AP2 (Agent Payments Protocol)**: Cryptographically signed human delegation mandates (Checkout & Payment Mandates) proving spending limits and auditability without exposing raw card numbers.
* **18.4 Machine-to-Machine Settlement — MPP (Machine Payment Protocol)**: Internet-native API micropayments, session spending limits, and automated card/stablecoin settlement between agents and services.

#### Section 19: Personal AI Agents (Cloud VMs vs. Local-First & New Gatekeepers)
* **19.1 From Chatbots to Always-On Personal Agents**: Managed cloud ecosystems (Meta Muse & Secure VMs, OpenAI Dots, Google Gemini Spark, Apple OS-level context) vs. sovereign local-first runtimes (OpenClaw).
* **19.2 Messaging-First UX & Proactive Execution**: WhatsApp/Telegram/iMessage interfaces, local Markdown vs. cloud graph memory, and proactive wakeups via cron, webhooks, and MCP Events.
* **19.3 Personal Agent Security**: Zero-exposure credential vaults, approval gates for irreversible actions, and defending against indirect prompt injection in emails and web pages.
* **19.4 Personal Agents as the New Distribution Gatekeeper**: Winning zero-click agent intermediation by pairing AEO, `poppy.json`, WebMCP, and AP2/UCP/ACP commerce rails.

---

### 🛡️ Part 6: Production AgentOps, Guardrails, Security & Economics
*Deploying, securing, governing, and maintaining production-grade agentic platforms.*

#### Section 20: AgentOps, Evaluations & Observability
* **20.1 Evaluating Non-Deterministic Systems**: Deterministic unit assertions, golden datasets, and LLM-as-a-Judge evals (RAGAS, promptfoo, pytest).
* **20.2 Full-Trace Observability**: Distributed tracing for multi-step agentic trees using OpenTelemetry, Langfuse, Phoenix, and Arize.
* **20.3 Prompt & Harness Lifecycle**: Version-controlled prompts, regression gates in CI, and production feedback loops.

#### Section 21: Agent Guardrails & Runtime Safety
* **21.1 Input & Output Guardrails**: Prompt injection/jailbreak defense, toxicity/topic filtering, PII detection & redaction (**Microsoft Presidio**), and strict schema sanitization.
* **21.2 Gateway-Level Guardrails**: Centralized pre-call, parallel during-call, and post-call policy enforcement via **LiteLLM Guardrails**, **Portkey**, and **Cloudflare AI Gateway**.
* **21.3 Guardrail Frameworks & Safety Classifiers**: **NVIDIA NeMo Guardrails** (Colang), **Guardrails AI**, **Lakera Guard**, open-weight classifiers (**LlamaGuard**, **ShieldGemma**), and managed cloud rails (**AWS Bedrock Guardrails**, **Azure AI Content Safety**, **Google Cloud Model Armor**).
* **21.4 Action, Tool-Call & Policy-as-Code Guardrails**: Intercepting side effects deterministically with **OPA (Open Policy Agent)** / **Cedar**, parameter allowlists, spend/rate circuit breakers, and read-only vs. irreversible HITL tiers.
* **21.5 Indirect Prompt Injection, Trajectory & Latency Patterns**: Isolating untrusted retrieved data (RAG/emails/webpages) from trusted instructions, detecting mid-run drift/exfiltration, and running classifier rails **in parallel** to protect P95 latency.

#### Section 22: Economics, Governance & Edge Deployment
* **22.1 Tokenomics**: Calculating unit economics, context window caching, and ROI per task.
* **22.2 Data Privacy & Compliance**: GDPR, SOC2, and data isolation in agent ecosystems.
* **22.3 Edge & Local Agent Deployment**: Running Small Language Models (SLMs) locally via Ollama / ONNX.

---

### 💼 Part 7: Technical Due Diligence & AI Investment Strategy (Investor & Founder Track)
*Evaluating AI startup defensibility, unit economics, organizational leverage, and production risk through an architect's lens.*

#### Section 23: Architecture Moats, Data Flywheels & Business Model Shifts
* **23.1 Reading an AI Architecture Diagram in 10 Minutes**: Separating durable IP (domain ontologies, deterministic invariants, stateful workflows) from thin prompt wrappers.
* **23.2 Model Commoditization & Vendor Lock-In Stress Test**: Assessing whether foundation model upgrades crush or supercharge a startup's moat.
* **23.3 Data Flywheel Myth vs. Reality**: Raw chat logs vs. structured human-correction loops and proprietary eval datasets.
* **23.4 SaaS-to-AaaS Valuation Mechanics**: Per-seat compression, outcome-based pricing, System of Record vs. System of Action, and sizing TAM against labor/services budgets.
* **23.5 Platform vs. Agency vs. AI Services Roll-Up**: Distinguishing scalable AaaS platforms from bespoke prompt-consulting shops via onboarding repeatability and margin trends.

#### Section 24: Unit Economics, Team Leverage & Production Risk Diligence
* **24.1 Software Margins (80%) vs. Naive AI Margins (45%)**: Auditing hidden AI COGS, compute scaling curves, and the 4 engineering levers of gross margin expansion (caching, SLM routing, pruning, batching).
* **24.2 AI-Native SDLC & Capital Efficiency**: Evaluating ARR per employee, CTO AI readiness, vibe-coded MVP rewrite cliffs, and enterprise "build vs. buy" churn risk.
* **24.3 The 5-Minute AgentOps Diligence Checklist**: Automated evals, multi-tenant memory isolation, cost-per-completed-task, and P95 reliability.
* **24.4 Security, Liability & Compliance Moats**: Assessing prompt-injection defense-in-depth, single-provider outage exposure, and how SOC2/GDPR/EU AI Act auditability unlocks enterprise deals.

---

### 🚀 Part 8: The Master Capstone Project
*Synthesizing all concepts into an end-to-end production application.*

#### Section 25: Capstone: The Autonomous Enterprise Operations Platform
* **25.1 Architecture & Domain Modeling**: Defining Bounded Contexts, Aggregates, and Clean Architecture boundaries.
* **25.2 Backend Services & Custom MCP Server**: Implementing core APIs and exposing them via MCP.
* **25.3 Multi-Agent Crew Implementation**: Building the autonomous orchestration loop with LangGraph.
* **25.4 Self-Healing CI/CD & Evals**: Setting up automated verification and safety guardrails.
* **25.5 Production Deployment & Review**: Deploying with token telemetry, tracing, and monitoring.

---

### 🎁 Bonus: Production Secrets & Optimisations
*Battle-tested field notes, pragmatic shortcuts, and real deployment war stories beyond textbook architectures.*

#### Bonus Section: Real-World Production Secrets & Optimisations
* **B.1 Latency & Perceived Speed Hacks**: Prompt prefix caching (KV-cache layout), chunked chat history eviction for multi-turn cache protection, model tiering/cascading, parallel tool execution, and streaming progress UX.
* **B.2 Token & Cost Compression**: Tool-output pruning inside the harness, exact & semantic caching layers, and splitting realtime vs. discounted async batch queues.
* **B.3 3 AM Production Survival**: Multi-provider rate-limit failover cascades, catching silent model drift via pinned snapshots & canary evals, idempotency keys for side-effecting tools, and hard runaway-loop kill switches.
* **B.4 Pragmatic Architecture Shortcuts**: Knowing when *not* to use an agent (replacing fragile steps with deterministic code/SQL), hybrid BM25 + vector + reranking retrieval, and shadow deployments on mirrored live traffic.
* **B.5 Real-World War Stories & Post-Mortems**: Anonymized lessons, cost/latency before-and-afters, and architectural refactors from live production systems.

---

### 🧰 Appendix: Complementary Tools & Platforms for Agents
*A curated ecosystem of open-source and paid infrastructure tools that give agents real-world capabilities (communication, identity, sandboxing, observability, and more). Maintained in full in [complementary-tools-and-platforms.md](agentic-ai/complementary-tools-and-platforms.md).*

* **Communication & Agent Identity**:
  * **[AgentMail](https://www.agentmail.to/)** *(Paid / API)*: Programmatic, dedicated email inboxes for AI agents with real-time inbound webhooks, two-way threading, isolated sender reputation, and audit logs.
  * **[Telnyx](https://telnyx.com/)** *(Paid / API)*: Carrier-grade programmable telephony, SMS/MMS, and low-latency Voice AI infrastructure (co-located STT/LLM/TTS, bidirectional WebSocket media streams, and global phone numbers).

---

## 🔗 Related Resources in this Repository

* **Foundational Course Modules**:
  * [Clean Architecture Guide](file:///Users/maxtomasello/git/own/content-creation/software-engineering/courses/clean-architecture/content/index.md)
  * [Domain-Driven Design Guide](file:///Users/maxtomasello/git/own/content-creation/software-engineering/courses/ddd/content/index.md)
  * [Microservices Architecture Guide](file:///Users/maxtomasello/git/own/content-creation/software-engineering/courses/microservices/content/index.md)
  * [Systems Design Guide](file:///Users/maxtomasello/git/own/content-creation/software-engineering/courses/systems-design/content/index.md)
* **Agentic Curricula**:
  * [Harness Engineering Syllabus](file:///Users/maxtomasello/git/own/content-creation/software-engineering/courses/agentic-ai/harness-engineering/content/index.md)
  * [Personal AI Agents Syllabus](file:///Users/maxtomasello/git/own/content-creation/software-engineering/courses/agentic-ai/personal-ai-agents/content/index.md)
  * [The AI-Native SDLC Curriculum](file:///Users/maxtomasello/git/own/content-creation/software-engineering/courses/agentic-ai/software-development/ai-native-sdlc/curriculum.md)
  * [SaaS to AaaS Syllabus](file:///Users/maxtomasello/git/own/content-creation/software-engineering/courses/agentic-ai/software-products/saas-to-aaas/content/index.md)
  * [Agentic Frontend & Generative UI Guide](file:///Users/maxtomasello/git/own/content-creation/software-engineering/courses/agentic-ai/software-products/saas-to-aaas/content/agentic-frontend-ui/index.md)
  * [Agentic Commerce & Machine Payments Guide](file:///Users/maxtomasello/git/own/content-creation/software-engineering/courses/agentic-ai/software-products/saas-to-aaas/content/agentic-commerce-payments/index.md)
  * [Agent Guardrails & Runtime Safety Guide](file:///Users/maxtomasello/git/own/content-creation/software-engineering/courses/agentic-ai/software-products/saas-to-aaas/content/agent-guardrails-safety/index.md)
  * [Bonus: Production Secrets & Optimisations](file:///Users/maxtomasello/git/own/content-creation/software-engineering/courses/agentic-ai/software-products/saas-to-aaas/content/bonus-production-secrets-optimisations/index.md)
  * [Complementary Tools & Platforms for Agents](file:///Users/maxtomasello/git/own/content-creation/software-engineering/courses/agentic-ai/complementary-tools-and-platforms.md)
  * [The Agentic AI Hub](file:///Users/maxtomasello/git/own/content-creation/software-engineering/agentic-ai-hub/README.md)
* **Funnel & Monetization Strategy**:
  * [AI-Native SDLC Spin-Off & Funnel Plan](file:///Users/maxtomasello/git/own/content-creation/software-engineering/ideas/funnels/ai-native-sdlc.md)
