# Complementary Tools & Platforms for Agents

A curated, living catalog of **open-source and paid tools, APIs, and infrastructure platforms** designed to work alongside AI agents in production—covering communication, identity, sandboxing, observability, memory, and execution.

---

## 📬 Communication & Agent Identity

| Tool / Platform | Model | What It Solves | Key Agent Use Cases |
| :--- | :--- | :--- | :--- |
| **[AgentMail](https://www.agentmail.to/)** | Paid / API | Purpose-built email infrastructure for AI agents (unlike SendGrid/SES, which optimize for outbound broadcasts). Programmatically provisions dedicated agent inboxes, real-time inbound webhooks, two-way thread state, isolated sender reputation (SPF/DKIM/DMARC), and full audit logs. | Autonomous support & triage inboxes, two-way outreach & scheduling agents, verification/OTP signup flows for browser agents, and multi-turn email negotiation. |
| **[Telnyx](https://telnyx.com/)** | Paid / API | Carrier-grade programmable telephony, SMS/MMS, and real-time Voice AI infrastructure built on its own private global network (co-located STT, LLM inference, and TTS to minimize conversational latency, plus bidirectional WebSocket media streams and global phone number provisioning). | Real-time inbound/outbound Voice AI agents, omnichannel voice-to-SMS workflows (e.g., texting booking links or verification codes mid-call), automated call routing, and scheduled outreach calls. |

---

## 🧩 Upcoming Categories (To Be Populated)
* **Sandboxes & Code Execution** *(e.g., ephemeral microVMs, containers, browser sandboxes)*
* **Auth, Payments & Identity** *(e.g., agent wallets, scoped OAuth vaults, metered billing)*
* **Observability, Tracing & Evals** *(e.g., trace viewers, eval runners, guardrails)*
* **Memory, Search & Data Connectors** *(e.g., web search APIs, crawl/scrape layers, managed memory stores)*
* **Orchestration & Durable Execution** *(e.g., workflow engines, queues, LLM gateways)*

---

*Tip: When adding a new tool, include its URL, pricing model (`Open Source`, `Freemium`, or `Paid`), the specific agent bottleneck it solves, and concrete production use cases.*
