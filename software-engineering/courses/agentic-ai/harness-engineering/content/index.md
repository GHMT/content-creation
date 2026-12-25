# Course Syllabus: Harness Engineering

This course teaches **Harness Engineering**—the discipline of designing, constraining, and operating the runtime environment around an LLM so that autonomous agents behave reliably in production. It serves as the shared architectural foundation for both **coding agents** (AI-Native SDLC) and **production agentic systems** (SaaS-to-AaaS).

> **Core Thesis**: *The foundation model is just the CPU; the harness is the operating system.* Most agent failures in production are environment, context, or feedback-loop failures—not model intelligence failures.

---

## 🗺️ Topic Map Overview

```mermaid
mindmap
  root((Harness Engineering))
    Architecture
      Model vs. Harness
      Control Plane vs. Data Plane
      Failure Modes
    Context Engineering
      Progressive Disclosure
      Context Budgets & Pruning
      Compaction & Summarization
    Execution & Control
      Loop Budgets & Timeouts
      Planning & Checkpoints
      Termination Criteria
    Tooling & Sandboxing
      Least-Privilege Permissions
      Isolated Runtimes
      Structured Tool I/O
    Verification & Feedback
      Deterministic Guardrails
      Compilers, Linters & Schemas
      Self-Correction Loops
    Evaluation & Replay
      Trajectory Recording
      Deterministic Replay
      Regression Eval Harnesses
```

---

## 📁 Curriculum Modules

### Module 1: The Model vs. The Harness
* **Why Models Alone Fail in Production**: Understanding non-determinism, drift, hallucinated actions, and compounding error rates over multi-step horizons.
* **Anatomy of an Agent Harness**: Separating the reasoning engine (LLM) from the deterministic control plane (orchestrator, state store, tool sandbox, verifiers).
* **Harness Design Principles**: Keep the harness thin where models improve, and strict where invariants, security, or determinism matter.

### Module 2: Context Engineering & Compaction
* **Context as a Scarce Resource**: Attention degradation ("context rot"), lost-in-the-middle effects, and token budgets.
* **Progressive Disclosure**: Loading instructions, repo maps, schemas, and skills on demand (e.g., `AGENTS.md`, lazy tool schemas) rather than stuffing everything into the system prompt.
* **Compaction & Memory Hygiene**: Summarizing tool outputs, truncating noisy logs, checkpointing intermediate state, and resetting stale context windows cleanly.

### Module 3: Execution Loops & Control Flow
* **Bounded Autonomy**: Step limits, token/cost budgets, wall-clock timeouts, and loop-detection breakers.
* **Explicit State & Planning Artifacts**: Separating planning from execution using persisted task lists, state machines, and resumable checkpoints.
* **Escalation & Termination Criteria**: Defining crisp "done" predicates, confidence thresholds, and Human-in-the-Loop (HITL) approval gates for high-impact actions.

### Module 4: Tool Scaffolding & Sandboxing
* **Designing Agent-Ergonomic Tools**: Minimal, composable tool surfaces, clear parameter schemas, and actionable error messages that help the agent self-recover.
* **Sandboxing & Isolation**: Running code execution, filesystem mutations, and network calls inside ephemeral containers, microVMs, or restricted sandboxes.
* **Least-Privilege Permissions**: Scoping credentials, read-only vs. write tools, approval policies, and audit trails for every external side effect.

### Module 5: Deterministic Feedback & Verification Loops
* **Shift from Prompting to Enforcement**: Moving critical rules out of prompts and into deterministic checks (JSON schemas, type checkers, custom architectural linters, policy engines).
* **Decode-Time vs. Post-Generation Enforcement**: Choosing between **logit-based structured generation** (constrained decoding via grammars/FSMs that prevent invalid syntax before tokens are sampled) and **post-generation validators** (Pydantic, compilers, semantic linters) paired with retry loops.
* **Closed-Loop Self-Correction**: Feeding structured verifier errors back into the agent loop so it can repair its own outputs before surfacing them.
* **Entropy & Garbage Collection**: Automated cleanup jobs and drift checks to keep long-lived workspaces, states, and knowledge bases healthy.

### Module 6: Trajectory Recording, Replay & Eval Harnesses
* **Capturing Full Trajectories**: Logging prompts, tool calls, tool outputs, state diffs, latency, and token usage as first-class artifacts.
* **Deterministic Replay & Mocking**: Replaying recorded sessions against new prompts, harness changes, or model versions without hitting live production APIs.
* **Continuous Eval Harnesses**: Running automated benchmark suites (e.g., `promptfoo`, `pytest`, custom rubrics) in CI to catch regressions whenever the model or harness changes.

### Module 7: Applying Harnesses Across Domains
* **Coding Agent Harnesses**: Workspace isolation, git worktrees, `AGENTS.md` / rulesets, compiler & test-runner feedback loops (connects to [The AI-Native SDLC](../../software-development/ai-native-sdlc/curriculum.md)).
* **Production Agentic System Harnesses**: Multi-tenant isolation, async queues, external API idempotency, guardrails, and SLO monitoring (connects to [Transforming SaaS into AaaS](../../software-products/saas-to-aaas/content/index.md)).
