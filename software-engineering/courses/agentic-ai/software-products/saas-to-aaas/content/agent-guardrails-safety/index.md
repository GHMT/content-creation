# Chapter: Agent Guardrails & Runtime Safety

While **Evaluations (Evals)** measure quality *offline* or *post-hoc*, **Guardrails** are active, defensive runtime controls that intercept inputs, tool calls, trajectories, and outputs *in real time* to prevent security breaches, data leaks, compliance violations, and runaway actions.

---

## 🗺️ Defense-in-Depth Guardrail Pipeline

```mermaid
flowchart LR
    In["User Input /<br>Untrusted Data"] --> G1["1. Input & Gateway Guardrails<br>(LiteLLM / Lakera / Presidio)"]
    G1 --> LLM["Agent Reasoning<br>(LLM)"]
    LLM --> G2["2. Action & Tool Guardrails<br>(OPA / Cedar / Spend Caps / HITL)"]
    G2 --> Tool["Tool / MCP Execution"]
    Tool --> G3["3. Indirect Injection &<br>Output Guardrails<br>(NeMo / Guardrails AI / Schemas)"]
    G3 --> Out["Safe User Output"]
```

---

## 🔑 Core Layers & Technologies

### 1. Input & Output Guardrails (Text & Data Safety)
* **Prompt Injection & Jailbreak Detection**: Blocking direct override attempts, system-prompt extraction, and adversarial payloads before they reach the model.
* **PII Detection & Redaction**: Masking or tokenizing sensitive data (SSNs, credit cards, emails, API keys, patient records) on both ingress and egress using deterministic detectors like **Microsoft Presidio** and regex/entropy scanners.
* **Topic, Toxicity & Schema Enforcement**: Keeping agents strictly within domain boundaries and guaranteeing valid, sanitized structured outputs.

### 2. Gateway-Level Guardrails (Centralized Enforcement)
* **Why at the Gateway?**: Enforcing guardrails at the LLM proxy layer guarantees that *every* agent, microservice, and team inherits the same safety, PII, and compliance policies without duplicating code in every repo.
* **Key Technologies**:
  * **[LiteLLM Guardrails](https://docs.litellm.ai/docs/proxy/guardrails/quick_start)**: Supports `pre_call` (block bad inputs before paying for tokens), `during_call` (run safety checks *in parallel* with LLM generation to hide latency), and `post_call` (redact PII or validate responses), with native plugins for Presidio, Lakera, Bedrock, Guardrails AI, and custom Python hooks.
  * **Portkey / Cloudflare AI Gateway**: Centralized routing, caching, PII masking, and policy enforcement across multiple LLM providers.

### 3. Guardrail Frameworks & Specialized Safety Models
* **Programmable Rail Frameworks**:
  * **NVIDIA NeMo Guardrails**: Uses **Colang** to define conversational, topical, and execution rails cleanly outside the prompt.
  * **Guardrails AI**: Open-source Python framework + Validator Hub for composing input/output validators and automated re-asking loops.
* **Dedicated Safety Classifiers & Managed APIs**:
  * **Open-Weight Safety Models**: **LlamaGuard**, **ShieldGemma** — small, fast classifiers purpose-built for low-latency moderation and policy classification.
  * **Enterprise & Cloud Safety APIs**: **Lakera Guard** (real-time prompt injection & indirect injection defense), **AWS Bedrock Guardrails**, **Azure AI Content Safety**, and **Google Cloud Model Armor**.

### 4. Action, Tool-Call & Policy-as-Code Guardrails
Text filters alone are not enough for *agents*—the real blast radius is in **tool calls and external side effects**:
* **Policy-as-Code Engines**: Intercept every tool invocation with deterministic rules via **OPA (Open Policy Agent)** or **Cedar** (e.g., *"Agent may read any customer record in Tenant X, may refund up to $50 automatically, must pause for human approval above $50, and may never delete production tables"*).
* **Parameter & Resource Bounds**: Enforcing strict allowlists on URLs, SQL queries (read-only views), file paths, and hard per-run step/token/dollar circuit breakers.
* **Read-Only vs. Irreversible Action Tiers**: Separating safe lookups from state-mutating actions with explicit Human-in-the-Loop (HITL) approval gates and idempotency keys.

### 5. Indirect Prompt Injection, Trajectory & Latency Patterns
* **Untrusted Data-Plane Isolation**: Treating retrieved RAG chunks, incoming emails, web pages, and third-party API responses as *untrusted data*—scanning them for hidden instructions before injecting them into the agent's context.
* **Behavioral & Trajectory Guardrails**: Detecting multi-step scope drift, infinite retry loops, and cross-tenant data exfiltration attempts mid-execution.
* **Parallel Guardrail Execution (Latency Protection)**: Running fast deterministic rules (regex/Presidio/OPA) synchronously (<10ms) and slower LLM/classifier rails **in parallel** (`during_call`) so safety doesn't wreck P95 response latency.

---

## 🛠️ Chapter Exercise
* **Hands-On**: Configure **LiteLLM** in front of an agent with (1) a **Presidio** PII redaction guardrail on input/output, (2) a **Lakera** or **LlamaGuard** prompt-injection check running in parallel, and (3) a deterministic **OPA** / Python policy hook that blocks any tool call exceeding a $50 spend cap unless human-approved.
