# 8-Month Social Automation Topic Bank (LinkedIn & X)

This folder contains an **8-month (240-day × 2 posts/day = 480 topics)** structured content bank feeding your **Make (make.com)** social automation workflow for **AI & Agentic AI** traffic generation.

## Files
- [topics.md](topics.md) — Human-readable Markdown tables of all 480 topics organized by Month 1–8 in exact publication order.
- [linkedin-x-topics.xlsx](linkedin-x-topics.xlsx) — Ready to upload to OneDrive/SharePoint (Microsoft 365 Excel) or Google Drive (Google Sheets) for Make.
- [linkedin-x-topics.csv](linkedin-x-topics.csv) — Plain-text CSV mirror of all 480 topics for easy git diffs and IDE extensions (*Edit CSV* / *Rainbow CSV*).

---

## Content Strategy & Rotation

- **100% AI & Agentic AI Focus:** Even foundational software architecture and distributed systems topics are framed explicitly around AI and Agentic AI systems.
- **Strict Circular Round-Robin Rotation:** Rows are pre-interleaved (`P1 → P2 → P3 → P4 → P5 → P6 → P7 → P8 → P1 → …`), completing a full 8-pillar cycle every 4 days. Consecutive posts never repeat the same pillar or target audience.
- **8 Pillars (60 topics each):**
  1. `Clean Architecture & DDD for AI`
  2. `Distributed Systems & Scale for AI`
  3. `AI-Native SDLC`
  4. `Harness Engineering`
  5. `AI Software Factory`
  6. `Core Agentic AI & MCP`
  7. `SaaS to AaaS & Multi-Agent`
  8. `AgentOps, Security & Tokenomics`
- **5 Target Audiences (96 topics each):** `Software Engineers`, `Tech Leads & Architects`, `Product Managers`, `Founders & CTOs`, and `Investors`.
- **Organic Authority Only:** No promotional CTAs, links, or course pitches—focused purely on building high-signal organic reach and authority.

---

## Spreadsheet Schema (Make-Ready)

| Column | Purpose in Make |
| :--- | :--- |
| `ID` | Unique row identifier (`TOPIC-001` – `TOPIC-480`) |
| `Day_Slot` | 8-month calendar slot (`Day 001 - AM` through `Day 240 - PM`) |
| `Status` | Filter on `Pending`; update to `Published` after posting |
| `Pillar` | Rotates circularly across all 8 AI pillars |
| `Target_Audience` | Rotates across Engineers, Tech Leads/Architects, PMs, Founders/CTOs, and Investors |
| `Post_Angle` | Rhetorical perspective (`Contrarian Take`, `Practical How-To`, `Deep Dive / Framework`, `Architecture Comparison`, `Production War Story / Pitfall`, `Future Shift`, `Strategic / Diligence Lens`) |
| `Post_Format` | Structural template (`Contrarian Reframe`, `Amateur vs. Pro`, `Mental Model / Equation`, `Step-by-Step Playbook`, `Hard Truth + Breakdown`, `Strategic / Diligence Lens`) |
| `Topic_Title` | Core subject of the post |
| `Core_Thesis_And_Key_Points` | Concrete technical/strategic points so the LLM stays sharp and non-generic |
| `Hook_Idea` | Alex Hormozi-style pattern-interrupt opening line seed |
| `Platform_Focus` | `Both`, `LinkedIn`, or `X` (use a Make Router to branch) |
| `LinkedIn_Post` | Blank; Make writes back the generated LinkedIn post text |
| `LinkedIn_URL` | Blank; Make writes back the live LinkedIn post URL |
| `LinkedIn_Published_Date` | Blank; Make writes `{{formatDate(now; "YYYY-MM-DD")}}` when published to LinkedIn |
| `X_Post` | Blank; Make writes back the generated X post text |
| `X_URL` | Blank; Make writes back the live X post URL |
| `X_Published_Date` | Blank; Make writes `{{formatDate(now; "YYYY-MM-DD")}}` when published to X |
| `Media_URL` | Direct `raw.githubusercontent.com/GHMT/public/...` URL for the 128 visual posts (blank for the 352 text-only posts) |
| `Media_Type` | `GIF` (96 slots, auto-posted by Make), `PDF_Carousel` (32 slots, 1/week LinkedIn Document upload), or blank (Text-only) |

---

## Recommended Make Scenario Flow (2 Posts/Day)
1. **Schedule Trigger**: Run twice daily (e.g., `09:00` AM and `17:00` PM).
2. **Google Sheets — Search Rows**: Column range **`A-S`**, filter where `Status` equals `Pending`, Limit `1`.
3. **Router (Platform)**:
   - **Branch 1 (LinkedIn):** `Simple Text Prompt` → **2-way Visual Router**:
     - If `Media_Type` equals `GIF` → `HTTP: Get a file` (`Media_URL`) → **`LinkedIn: Create a User Image Post`**
     - Otherwise (blank or `PDF_Carousel`) → **`LinkedIn: Create a User Text Post`** *(or upload the `.pdf` link manually via LinkedIn's Add a document button)*
     - → **Google Sheets: Update a Row** (`Status = Published`, `LinkedIn_Post`, `LinkedIn_URL`, `LinkedIn_Published_Date`)
   - **Branch 2 (X):** `Simple Text Prompt` → **2-way Visual Router**:
     - If `Media_Type` equals `GIF` → `HTTP: Get a file` (`Media_URL`) → **`X: Upload Media`** → **`X: Create a Post`**
     - Otherwise → **`X: Create a Post`**
     - → **Google Sheets: Update a Row** (`Status = Published`, `X_Post`, `X_URL`, `X_Published_Date`)

---

## Make LLM Prompt Templates (Alex Hormozi-Style, Varied Structures)

Map the columns from **Google Sheets — Search Rows** into each `Make AI Toolkit → Simple Text Prompt` module:

### Branch 1: LinkedIn Prompt
```text
You are a Principal AI Architect, hands-on systems engineer, and technical founder who works closely with software engineers, tech leads, product managers, founders, CTOs, and investors.
Adapt your depth, examples, and vocabulary specifically to the Target Audience below.
Write in a direct, wise, high insight-per-word style (inspired by Alex Hormozi): zero fluff, plain everyday language explaining deep AI and software engineering truths.

Write ONE LinkedIn post from this brief:
- Pillar: {{Pillar}}
- Target Audience: {{Target_Audience}}
- Angle: {{Post_Angle}}
- Structural Format: {{Post_Format}}
- Topic: {{Topic_Title}}
- Core Thesis & Key Points: {{Core_Thesis_And_Key_Points}}
- Hook Seed: {{Hook_Idea}}

Follow ONLY the structure matching "{{Post_Format}}":
- If "Contrarian Reframe": Open with a sharp counterintuitive claim -> explain why the common assumption breaks in real systems -> show the better engineering approach -> end with 1 memorable closing sentence.
- If "Amateur vs. Pro": Open with a crisp real-world observation -> give 3-4 concrete behavioral contrasts (vary the phrasing naturally) -> end with 1 punchy takeaway.
- If "Mental Model / Equation": Open with a memorable mental model or simple equation -> break down each component in 1-2 short lines with real trade-offs -> end with 1 quotable summary.
- If "Step-by-Step Playbook": Open with a concrete bottleneck -> give 3-5 numbered, practical steps engineers/leaders can apply immediately -> end with 1 crisp rule of thumb.
- If "Hard Truth + Breakdown": Open with a vivid 2-line production failure scenario -> diagnose the root cause -> give the concrete fix -> end with 1 hard-won lesson.
- If "Strategic / Diligence Lens": Open with a sharp executive or investor question -> unpack 3 economic, moat, or diligence trade-offs -> end with 1 strategic truth.

Anti-Repetition & Formatting Rules:
1. Vary your openings, transitions, and sentence rhythm organically—avoid falling back on repetitive rhetorical formulas.
2. Length: 110-190 words, short scannable paragraphs with generous line breaks, 0-2 relevant hashtags max.
3. NEVER use Markdown formatting (**bold**, *italics*, # headings, backticks). If you want to emphasize the opening hook line or a short key phrase, use clean Unicode bold sparingly instead of Markdown asterisks.
4. Strictly NO promotional CTAs, NO links, NO emojis, NO forced "What do you think? Comment below!" endings, and NO AI clichés ("game-changer", "delve", "unlock", "in today's world").
5. Output ONLY the final LinkedIn post text—no quotes, no intro, no commentary.
```

### Branch 2: X Prompt
```text
You are a Principal AI Architect, hands-on systems engineer, and technical founder who works closely with software engineers, tech leads, product managers, founders, CTOs, and investors.
Adapt your examples and framing specifically to the Target Audience below.
Write in a sharp, aphoristic, zero-fluff style: plain English explaining deep AI and software engineering truths.

Write ONE X (Twitter) post from this brief:
- Pillar: {{Pillar}}
- Target Audience: {{Target_Audience}}
- Angle: {{Post_Angle}}
- Structural Format: {{Post_Format}}
- Topic: {{Topic_Title}}
- Core Thesis & Key Points: {{Core_Thesis_And_Key_Points}}
- Hook Seed: {{Hook_Idea}}

Rules:
1. Strictly under 260 characters total.
2. Match the angle naturally (a crisp observation, mini-equation, 2-line scenario, or sharp question) and vary your phrasing organically.
3. NEVER use Markdown (**bold**, *italics*, backticks), hashtags, emojis, links, promotional CTAs, or AI clichés. Unicode bold may be used sparingly for emphasis if needed.
4. Output ONLY the final X post text—no quotes, no character counts, no commentary.
```
