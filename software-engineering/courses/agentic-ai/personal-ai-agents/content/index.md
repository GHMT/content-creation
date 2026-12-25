# Course Syllabus: Personal AI Agents

This course covers the architecture, security model, and strategic impact of **Personal AI Agents**—persistent, always-on autonomous assistants that live alongside a user across messaging apps, browsers, and personal workspaces. It addresses both sides of the equation: **building your own sovereign personal agent** and **architecting products to be discovered and operated by users' personal agents**.

> **Core Thesis**: *Personal AI agents are transitioning from turn-by-turn chatbots into persistent digital proxies—becoming the next major distribution gatekeeper between users and every software or commerce product on the internet.*

---

## 🗺️ Topic Map Overview

```mermaid
mindmap
  root((Personal AI Agents))
    Market Landscape
      Managed Cloud VMs
      Local-First Open Source
      OS-Level Assistants
    Runtime & Isolation
      Per-User Cloud VMs
      Local Hardware & VPS
      Browser & Credential Vaults
    Memory & Continuity
      Cloud Context Graphs
      Local Markdown Memory
      Privacy & Data Sovereignty
    UX & Proactivity
      Messaging-First Interfaces
      MCP Events & Webhooks
      Cron & Background Routines
    Distribution Gatekeeper
      Zero-Click Intermediation
      poppy.json & AEO
      WebMCP & AP2 Mandates
```

---

## 📁 Curriculum Modules

### Module 1: From Chatbots to Always-On Personal Agents
* **The Paradigm Shift**: Moving from reactive Q&A chat windows to persistent agents that run 24/7, hold long-term context, and complete multi-step chores asynchronously.
* **The Two Market Camps**:
  * **Managed Cloud Agents (Convenience & Distribution)**: Meta **Muse** (Muse Secure VM + WhatsApp/Instagram + Muse for Small Business), OpenAI **ChatGPT "Dots"** (persistent cloud VMs & browsers), Google **Gemini Spark** (native Workspace memory & action canvas), and **Apple OS-Level Personal Context** (on-device + Private Cloud Compute).
  * **Local-First / Self-Hosted Agents (Control & Sovereignty)**: Open-source runtimes like **OpenClaw** running on personal hardware (Mac Mini / laptop / VPS) with swappable LLM providers and zero vendor lock-in.

### Module 2: Runtime Architectures — Cloud VMs vs. Local-First
* **Per-User Secure VMs**: How cloud platforms isolate each user's persistent Linux environment, browser session, and filesystem (e.g., Meta's Secure VM model).
* **Local-First Agent Runtimes**: Running lightweight agent gateways on local hardware or a private VPS, bridging local files, calendars, CLI tools, and personal APIs.
* **Architectural Trade-offs**: Comparing latency, monthly compute cost, privacy/data sovereignty, always-on uptime, and model portability.

### Module 3: Persistent Personal Memory & Sovereignty
* **Cloud Graph Memory vs. Local Files**: Managed vector/graph memory stores vs. human-readable, git-versioned Markdown memory files.
* **Context Hygiene Over Months & Years**: Memory consolidation, decay/pruning of stale facts, preference extraction, and preventing cross-context leakage (personal vs. work).

### Module 4: Messaging-First UX & Proactive Execution
* **Chat Apps as the Universal UI**: Why WhatsApp, Telegram, iMessage, Slack, and Discord beat standalone dashboards for personal agents.
* **Proactive Wakeups**: Combining scheduled cron routines, inbound email/SMS webhooks (e.g., AgentMail, Telnyx), and **MCP Events** so agents act on real-world triggers without waiting for a prompt.

### Module 5: Security, Credentials & Human-in-the-Loop
* **Zero-Exposure Credential Patterns**: Keeping passwords, OAuth refresh tokens, and payment credentials out of the LLM context window.
* **Approval Gates & Reversibility**: Distinguishing read-only lookups from irreversible side effects (sending emails, transferring funds, booking travel) with crisp confirmation prompts.
* **Prompt Injection in the Wild**: Defending personal agents against indirect prompt injections hidden inside incoming emails, calendar invites, and web pages.

### Module 6: Personal Agents as the New Distribution Gatekeeper
* **The Historical Shift**: Search Engines (SEO) → App Stores (ASO) → Social Feeds (Algorithms) → **Personal AI Agents (AEO + Agent Protocols)**.
* **When Your User Never Visits Your UI**: What happens to brand loyalty, upsell modals, ads, and UI-based moats when a user's personal agent compares options, negotiates, and checks out invisibly.
* **Making Your Product Agent-Ready**: Combining **AEO** (`llms.txt`, `JSON-LD`, `ai-catalog.json`, `ard.json`), **Personal Agent Protocol (`poppy.json`)**, **WebMCP / MCP**, and **Agentic Commerce (`UCP`, `ACP`, `AP2`, `MPP`)** so personal agents choose and transact with your product.

### Module 7: Hands-On Capstone — Build & Harden Your Own Personal Agent
* Deploy a local-first personal agent connected to a messaging channel (Telegram/WhatsApp/Slack), backed by persistent Markdown memory, scoped MCP tools, a proactive daily briefing/triage trigger, and explicit approval gates for external actions.
