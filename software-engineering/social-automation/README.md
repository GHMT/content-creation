# 7-Month Social Automation Topic Bank (LinkedIn & X)

This folder contains a **7-month (210-day × 2 posts/day = 420 topics)** structured content bank feeding your **Make (make.com)** social automation workflow for **AI & Agentic AI** traffic generation (giving you a full 6-month runway plus 1 month of buffer).

## Files
- [topics.md](topics.md) — Human-readable Markdown tables of all 420 topics organized by Month 1–7 in exact publication order.
- [linkedin-x-topics.xlsx](linkedin-x-topics.xlsx) — Ready to upload to OneDrive/SharePoint (Microsoft 365 Excel) or Google Drive (Google Sheets) for Make.
- [linkedin-x-topics.csv](linkedin-x-topics.csv) — Plain-text CSV mirror of all 420 topics for easy git diffs and IDE extensions (*Edit CSV* / *Rainbow CSV*).

---

## Content Strategy & Rotation

- **100% AI & Agentic AI Focus:** Even foundational software architecture and distributed systems topics are framed explicitly around AI and Agentic AI systems.
- **Strict Circular Round-Robin Rotation:** Rows are pre-interleaved (`P1 → P2 → P3 → P4 → P5 → P6 → P7 → P1 → …`), completing a full 7-pillar cycle every 3.5 days. Consecutive posts never repeat the same pillar or target audience.
- **7 Pillars (60 topics each):**
  1. `Clean Architecture & DDD for AI`
  2. `Distributed Systems & Scale for AI`
  3. `AI-Native SDLC`
  4. `Harness Engineering`
  5. `Core Agentic AI & MCP`
  6. `SaaS to AaaS & Multi-Agent`
  7. `AgentOps, Security & Tokenomics`
- **5 Target Audiences (84 topics each):** `Software Engineers`, `Tech Leads & Architects`, `Product Managers`, `Founders & CTOs`, and `Investors`.
- **Organic Authority Only:** No promotional CTAs, links, or course pitches—focused purely on building high-signal organic reach and authority.

---

## Spreadsheet Schema (Make-Ready)

| Column | Purpose in Make |
| :--- | :--- |
| `ID` | Unique row identifier (`TOPIC-001` – `TOPIC-420`) |
| `Day_Slot` | 7-month calendar slot (`Day 001 - AM` through `Day 210 - PM`) |
| `Status` | Filter on `Pending`; update to `Published` after posting |
| `Pillar` | Rotates circularly across all 7 AI pillars |
| `Target_Audience` | Rotates across Engineers, Tech Leads/Architects, PMs, Founders/CTOs, and Investors |
| `Post_Angle` | Rhetorical perspective (`Contrarian Take`, `Practical How-To`, `Deep Dive / Framework`, `Architecture Comparison`, `Production War Story / Pitfall`, `Future Shift`, `Strategic / Diligence Lens`) |
| `Post_Format` | Structural template (`Contrarian Reframe`, `Amateur vs. Pro`, `Mental Model / Equation`, `Step-by-Step Playbook`, `Hard Truth + Breakdown`, `Strategic / Diligence Lens`) |
| `Topic_Title` | Core subject of the post |
| `Core_Thesis_And_Key_Points` | Concrete technical/strategic points so the LLM stays sharp and non-generic |
| `Hook_Idea` | Alex Hormozi-style pattern-interrupt opening line seed |
| `Platform_Focus` | `Both`, `LinkedIn`, or `X` (use a Make Router to branch) |
| `Published_Date` | Blank; Make writes `{{formatDate(now; "YYYY-MM-DD")}}` on publish |

---

## Recommended Make Scenario Flow (2 Posts/Day)
1. **Schedule Trigger**: Run twice daily (e.g., `09:00` AM and `17:00` PM).
2. **Excel / Google Sheets — Search Rows**: Filter where `Status` equals `Pending`, Limit `1`. Because the rows are pre-sorted in round-robin order, Make automatically rotates pillars and audiences with zero extra routing logic.
3. **LLM Module (OpenAI / Claude / Gemini)**: Pass the row fields into the Hormozi-style prompt below to return structured JSON (`linkedin_post`, `x_post`).
4. **Router**:
   - Branch 1 (`Platform_Focus` is `Both` or `LinkedIn`) → **LinkedIn: Create a User Text Post**
   - Branch 2 (`Platform_Focus` is `Both` or `X`) → **X (Twitter): Create a Post**
5. **Excel / Google Sheets — Update a Row**: Set `Status = Published` and `Published_Date = {{formatDate(now; "YYYY-MM-DD")}}`.

---

## Make LLM Prompt Template (Alex Hormozi-Style Authority)

Map the columns from Step 2 into your LLM module's prompt:

```text
You are a Principal AI Architect, technical founder, and advisor to CTOs and investors.
Your writing style is inspired by Alex Hormozi: direct, wise, high insight-per-word density, zero fluff, using simple everyday words to explain deep AI and engineering truths.

Write two platform-native posts (LinkedIn + X) from this brief:
- Pillar: {{Pillar}}
- Target Audience: {{Target_Audience}}
- Angle: {{Post_Angle}}
- Structural Format: {{Post_Format}}
- Topic: {{Topic_Title}}
- Core Thesis & Key Points: {{Core_Thesis_And_Key_Points}}
- Hook Seed: {{Hook_Idea}}

Style & Structure Rules:
1. Line 1 (Pattern-Interrupt Hook): Open with a sharp, bold 1-line truth that challenges a common assumption.
2. Lines 2–3 (The Reframe): Contrast what most teams/founders/investors believe vs. what actually happens in reality.
3. Body (Concrete Mechanism): Deliver 3–5 crisp lines using real mechanics, trade-offs, a mental model, or an Amateur vs. Pro contrast—never vague generic advice.
4. Final Line (The Punchline): Close with one memorable, quotable 1-sentence takeaway people want to bookmark or repost.
5. Readability: Short sentences. Plain English even on deep AI architecture topics. Generous line breaks.
6. Strictly forbidden: NO promotional CTAs, NO links, NO course pitches, NO emojis, NO forced "What do you think? Comment below!" endings, and NO AI clichés ("game-changer", "delve", "unlock", "in today's rapidly evolving world", "let's dive in").

Platform Constraints:
- LinkedIn: 110–200 words, scannable micro-paragraphs, 0–2 relevant hashtags max.
- X: Under 260 characters, single punchy aphorism or 3-line contrast take, 0 hashtags.

Return valid JSON only:
{
  "linkedin_post": "...",
  "x_post": "..."
}
```
