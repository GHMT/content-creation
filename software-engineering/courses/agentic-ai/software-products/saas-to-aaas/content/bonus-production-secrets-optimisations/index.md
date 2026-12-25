# Bonus Chapter: Production Secrets & Optimisations

This bonus chapter goes beyond textbook architectures to share **battle-tested field notes, pragmatic shortcuts, and hard-won lessons** from deploying real software and agentic products to production.

> **Why a Bonus Chapter?** Most courses stop at "it works on localhost." In production, latency spikes, silent model updates, runaway loops, and hidden token bills are what actually break products and margins.

---

## 🔑 Core Lessons & Field Secrets

### 1. Latency & Perceived Speed Hacks
* **Prompt Prefix Caching (KV-Cache Architecture)**: Structure every prompt strictly from *most static* (system instructions, tool definitions, shared domain context) to *most dynamic* (user query, recent tool outputs). One misplaced timestamp at the top of a system prompt can destroy your cache hit rate and multiply both latency and cost.
* **Chunked Chat History Eviction (Multi-Turn Cache Protection)**:
  * *Why*: Once a conversation fills its history window, a naive sliding window drops the oldest turn on every new message—which shifts the prompt prefix and invalidates the prompt cache on *every single turn* (forcing you to pay full cache-write cost over and over).
  * *Impact*: Evicting history in fixed chunks (e.g., 4 turns at a time) keeps the prefix stable between eviction boundaries, preserving high cache hit rates across long multi-turn conversations.
* **Model Tiering & Cascading**: Never pay frontier-model latency and pricing for routing, intent classification, or simple JSON extraction. Cascade from fast Small Language Models (SLMs) to frontier models only when complexity or uncertainty warrants it.
* **Parallel Tool Execution & Perceived-Latency UX**: Execute independent tool calls concurrently, stream intermediate progress narrations (e.g., *"Querying billing ledger..."*), and use optimistic UI updates so a 6-second agent workflow feels responsive.

### 2. Token & Cost Compression Secrets
* **Tool-Output Pruning**: Raw HTML, verbose API payloads, and giant stack traces rapidly bloat context windows and degrade reasoning. Strip, filter, and summarize tool outputs *inside the harness* before injecting them back into the LLM context.
* **Exact & Semantic Response Caching**: Cache deterministic lookups and high-frequency user intents at the gateway layer so repeat requests never hit an LLM.
* **Batch vs. Realtime Splitting**: Separate user-facing synchronous turns from background work (memory consolidation, evals, enrichment, summarization) and push background jobs to discounted async batch queues.

### 3. 3 AM Production Survival (Failure Modes Nobody Talks About)
* **Provider Outages & Rate-Limit Cascades**: Build multi-provider failover trees with jittered exponential backoff and graceful degradation paths when your primary LLM provider throttles or goes down.
* **Silent Model Drift**: Foundation model providers periodically update snapshots or quantization under the hood. Pin exact model versions in production and run automated canary evals before promoting any version bump.
* **Idempotency & Runaway-Loop Kill Switches**: Enforce idempotency keys on every side-effecting tool (payments, emails, database mutations) so retries never cause duplicate actions, and wire hard per-run step/token/dollar circuit breakers to stop infinite loops cold.

### 4. Pragmatic Architecture Secrets
* **When *Not* to Use an Agent**: The highest-leverage optimization in production is often *deleting* an agent step and replacing it with deterministic code, a state machine, regex, or a SQL query. Reserve LLMs strictly for ambiguity.
* **Constrained Decoding Gotchas (Logit-Based Structured Generation)**:
  * *Why*: Forcing strict JSON/grammar masks at decode time eliminates syntax errors, but can silently degrade reasoning quality if the model is forced to emit structured fields before "thinking," and deeply nested/recursive schemas can add noticeable grammar-compilation latency on the first call.
  * *Impact*: Put a `reasoning` / `scratchpad` field first in the schema (or decouple free-form reasoning from a fast formatting pass), and keep production schemas flat and cached.
* **Hybrid Retrieval Over Naive RAG**: Combine lexical search (BM25) with vector embeddings and a lightweight reranker—pure vector search routinely misses exact IDs, error codes, and product SKUs.
* **Shadow Deployments & Canary Prompts**: Replay or mirror a slice of live production traffic against candidate prompts/models silently in the background to compare latency, cost, and eval scores before exposing users.

### 5. Real-World War Stories & Post-Mortems
* *Space reserved for anonymized production case studies, real incident breakdowns, before/after latency & cost benchmarks, and architecture refactors from live deployments.*

---

## 🛠️ Bonus Exercise
* **Production Audit**: Take an existing agentic workflow (or the Capstone project) and apply three optimizations: (1) reorder the prompt for prefix caching, (2) add a tool-output pruner, and (3) replace at least one non-deterministic LLM step with deterministic code. Measure before/after P95 latency and cost per run.
