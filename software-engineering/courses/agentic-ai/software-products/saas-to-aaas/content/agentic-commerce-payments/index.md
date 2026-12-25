# Chapter: Agentic Commerce & Machine Payments

Traditional e-commerce and payment rails assume a human clicking through a checkout page, entering a card number, and solving a 3DS challenge. When autonomous agents browse, compare, negotiate, and pay on behalf of users or other services, software needs a **3-layer Agentic Commerce & Payment Stack**.

---

## 🗺️ The 3-Layer Agentic Commerce Stack

```mermaid
graph TD
    L1["Layer 1: Commerce & Merchant Lifecycle<br>ACP (OpenAI + Stripe) & UCP (Google + Shopify)"] --> L2["Layer 2: Authorization & Delegation Mandates<br>AP2 (Agent Payments Protocol)"]
    L2 --> L3["Layer 3: Machine-to-Machine Settlement<br>MPP (Machine Payment Protocol) & HTTP Micropayments"]
```

---

## 🔑 Core Protocols

### 1. Commerce & Merchant Lifecycle Layer (Discovery, Carts & Checkout)
* **ACP (Agentic Commerce Protocol)** *(OpenAI + Stripe)*:
  * A streamlined, checkout-centric open protocol enabling agent-triggered purchases (e.g., instant in-chat checkout).
  * Standardizes product feed mapping, checkout session creation, shipping/tax calculation, and secure payment token handoff to merchants.
* **UCP (Universal Commerce Protocol)** *(Google + Shopify + retail partners)*:
  * A full-lifecycle open commerce standard spanning product discovery, catalog search, identity/account linking (OAuth), cart & checkout orchestration, and post-purchase order management across AI surfaces.

### 2. Authorization & Trust Layer (Delegation & Mandates)
* **AP2 (Agent Payments Protocol)** *(Google / FIDO Alliance + payment networks)*:
  * Solves the core trust question: *"Did a real human actually authorize this agent to spend this amount on this item?"*
  * Uses **cryptographically signed mandates** (Checkout Mandates & Payment Mandates) to establish a verifiable, auditable delegation chain with explicit spending caps—without ever exposing raw card credentials to the LLM.

### 3. Settlement & Micropayment Layer (Machine-to-Machine Value Transfer)
* **MPP (Machine Payment Protocol)** *(Stripe + Tempo)*:
  * An internet-native settlement standard built for high-frequency machine-to-machine transactions, usage-based API micropayments, and recurring agent-to-service billing.
  * Uses session-based spending limits so agents can pay APIs, data providers, or MCP servers automatically via cards or stablecoins—without human checkout friction.

---

## 🛠️ Chapter Exercise
* **End-to-End Flow Design**: Trace an autonomous travel-booking agent from start to finish: discovering inventory via **UCP/ACP**, obtaining a human-signed spending cap via **AP2**, and paying per-query flight-data APIs along the way via **MPP**.
