# Course Syllabus: Transforming SaaS into AaaS (Agents as a Service)

This is the main syllabus and navigation index for the SaaS-to-AaaS course, detailing how to engineer stateful, multi-tenant agentic platforms on top of standard SaaS software patterns.

---

## 🗺️ Topic Map Overview

```mermaid
mindmap
  root((SaaS to AaaS))
    Foundational Engineering
      Auth & Security
      DDD & Separation of Concerns
      Clean Architecture
      System Quality Attributes
    Orchestration & Reasoning
      Reasoning Engines
      LangGraph & CrewAI
      Human in the Loop
    Infrastructure
      MCP Servers & WebMCP
      AEO vs. AX (Discovery & Agent UX)
      NLWeb, A2A & auth.md
      LLM Gateways & Rate Limiting
    Agentic Frontend & UI
      AG-UI & MCP Apps
      A2UI & OpenUI
    Agentic Commerce & Payments
      ACP & UCP
      AP2 Mandates
      MPP Settlement
    State & Memory
      Short vs Long Term
      Multi-tenancy
      GraphRAG
    Operations
      Tokenomics
      Evals & Observability
      Streaming Tokens
      AgentOps
    Agent Guardrails & Safety
      LiteLLM & Gateway Rails
      NeMo, Guardrails AI & Lakera
      OPA / Cedar Tool Policies
      Presidio PII & Indirect Injection
    Investor & Valuation Lens
      Moats vs Thin Wrappers
      Gross Margin Engineering
      Outcome Pricing & TAM
      Technical Due Diligence
    Bonus: Production Secrets
      KV-Cache & Latency Hacks
      Token Compression
      3 AM Failure Survival
      Real-World War Stories
```

---

## 📚 Course Chapters

| Chapter | Title | Focus Areas | Guide Link |
| :--- | :--- | :--- | :--- |
| **Chapter 1** | **Foundational Software Engineering** | Auth boundaries, DDD, Clean Architecture, System -ilities | [Chapter 1 Guide](file:///Users/maxtomasello/git/own/software-engineering/courses/saas-to-aaas/content/1-foundational-engineering/index.md) |
| **Chapter 2** | **Orchestration & Reasoning** | ReAct loops, LangGraph, CrewAI, HITL, execution patterns | [Chapter 2 Guide](file:///Users/maxtomasello/git/own/software-engineering/courses/saas-to-aaas/content/2-orchestration-reasoning/index.md) |
| **Chapter 3** | **Infrastructure & Integration** | MCP (Tasks & Events), WebMCP, AEO vs. AX (`llms.txt`, `ai-catalog.json`, `ard.json`, `poppy.json`, JSON-LD), NLWeb, A2A, `auth.md`, LLM gateways | [Chapter 3 Guide](3-infrastructure-integration/index.md) |
| **Chapter 3B** | **Agentic Frontend & Generative UI** | AG-UI, MCP Apps (SEP-1865), A2UI, OpenUI (transport vs. declarative UI generation) | [Agentic Frontend Guide](agentic-frontend-ui/index.md) |
| **Chapter 3C** | **Agentic Commerce & Machine Payments** | ACP, UCP, AP2 mandates, MPP machine settlement | [Agentic Commerce Guide](agentic-commerce-payments/index.md) |
| **Chapter 4** | **State & Memory Systems** | Short & long-term memory, Multi-tenant isolation | [Chapter 4 Guide](file:///Users/maxtomasello/git/own/software-engineering/courses/saas-to-aaas/content/4-state-memory/index.md) |
| **Chapter 5** | **Knowledge Retrieval** | GraphRAG, Vector RAG pipelines, help center integrations | [Chapter 5 Guide](file:///Users/maxtomasello/git/own/software-engineering/courses/saas-to-aaas/content/5-knowledge-retrieval/index.md) |
| **Chapter 6** | **Operations, Security & Tokenomics** | Evals, Observability, AgentOps, streaming, billing plans | [Chapter 6 Guide](6-operations-security-tokenomics/index.md) |
| **Chapter 6B** | **Agent Guardrails & Runtime Safety** | LiteLLM Guardrails, Presidio, NeMo Guardrails, Guardrails AI, Lakera, LlamaGuard, OPA/Cedar tool policies, parallel latency patterns | [Agent Guardrails Guide](agent-guardrails-safety/index.md) |
| **Chapter 7** | **AaaS Valuation, Moats & Technical Due Diligence** | Thin wrappers vs. IP, gross margin engineering, outcome pricing, investor diligence checklist | *Planned* |
| **Bonus** | **Production Secrets & Optimisations** | KV-cache layout, model cascading, token pruning, 3 AM failover & idempotency, real-world war stories | [Bonus Chapter Guide](bonus-production-secrets-optimisations/index.md) |

---

## 📖 Global References
*   [Course Reference Library](file:///Users/maxtomasello/git/own/software-engineering/courses/saas-to-aaas/references/README.md) — Research papers and technical reading list.
