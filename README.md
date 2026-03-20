<div align="center">

# 🚀 GTM Strategy Builder

**Generate complete go-to-market plans for any vertical in minutes.**

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)

---

*Stop building GTM plans in slide decks.*
*Pick a vertical, set your budget, get a plan.*

</div>

---

## 🎯 What This Does

In plain English: **you tell it what you're selling, who you're selling to, and how much you have to spend — it builds the entire go-to-market plan for you.**

You configure four inputs:

1. **Product description** — what you're bringing to market
2. **Target vertical** — which industry you're entering (7 verticals supported)
3. **Budget tier** — Startup (<$50K), Growth ($50K-$200K), or Enterprise ($200K+)
4. **Timeline** — 3 months, 6 months, or 12 months

You get back a 7-section GTM plan:

1. **ICP Definition** — exactly who to target (firmographics, buyer personas, buying signals)
2. **Channel Strategy** — ranked channels with budget allocation %, effectiveness scores, and scaling notes
3. **Messaging Framework** — positioning, persona-specific value props, competitive differentiation
4. **Pricing Model** — freemium vs. enterprise vs. usage-based with reasoning
5. **Launch Timeline** — phased milestones with specific deliverables
6. **KPI Dashboard** — target metrics by phase (MQLs, SQLs, pipeline, CAC, MRR)
7. **Risk Assessment** — top risks with probability, impact, and mitigation plans

---

## 🔥 The Problem It Solves

Every time a company enters a new vertical, someone spends 2-4 weeks building a GTM plan in Google Slides. They research the market, guess at channel effectiveness, copy-paste a pricing page from a competitor, and present it to the board.

The problem:

> **Most GTM plans are built on intuition, not data.** Which channels actually work for healthcare buyers? What's the typical sales cycle in fintech? Should you price freemium or enterprise for media companies? The answers exist, but they're scattered across the team's collective experience and a dozen analyst reports no one reads.

This tool codifies 15 years of go-to-market knowledge into a structured planning engine. Every recommendation is traceable back to vertical-specific data: buyer behavior patterns, channel effectiveness ratings, budget cycle timing, competitive landscapes, and regulatory constraints.

**The output isn't a template — it's a plan that adapts to your specific combination of product, vertical, budget, and timeline.**

---

## ⚙️ How It Works

```mermaid
flowchart LR
    A["📝 Your Inputs\nProduct + Vertical\n+ Budget + Timeline"] --> B["🏢 Vertical Data\n7 Industries\nBuyer Behavior"]
    B --> C["📢 Channel Engine\n10 Channels\nEffectiveness Ratings"]
    C --> D["🧮 Plan Generator\nCombines All Inputs"]
    D --> E["📋 Complete GTM Plan\n7 Sections"]

    style A fill:#4A90D9,stroke:#2C5F8A,color:#fff
    style B fill:#7B68EE,stroke:#5A4CB5,color:#fff
    style C fill:#F5A623,stroke:#C4841A,color:#fff
    style D fill:#50C878,stroke:#3A9A5B,color:#fff
    style E fill:#FF6B6B,stroke:#CC5555,color:#fff
```

**Step by step:**

1. **You configure inputs** — Product description (free text), target vertical (dropdown), budget tier, and timeline.

2. **Vertical data loads** — The engine pulls rich market intelligence for your target vertical: buyer personas, pain points, budget cycles, competitive landscape, regulatory requirements, and ICP firmographics.

3. **Channel scoring** — 10 GTM channels are scored 1-10 for effectiveness in your specific vertical, then filtered by budget tier feasibility. Budget is allocated proportionally to effectiveness scores.

4. **Plan generation** — The planner combines all inputs to produce messaging (tailored to vertical pain points), pricing (based on buyer tech maturity and deal cycle), timeline (phased for your duration), KPIs (scaled to your budget), and risks (vertical-specific).

5. **Export** — Download the complete plan as a text file for team distribution.

---

## 📊 Sample Plan Excerpt

*Inputs: AI analytics platform → Media/Entertainment → Growth ($50K-$200K) → 6 months*

### Channel Strategy (top 3 of 5)

| Channel | Effectiveness | Budget % | Time to Impact |
|---------|:------------:|:--------:|----------------|
| **Industry Events & Conferences** | 9/10 | 23.7% | 1-3 months post-event |
| **Account-Based Marketing** | 8/10 | 21.1% | 60-90 days for engagement |
| **Strategic Partnerships** | 8/10 | 21.1% | 3-6 months to establish |

### Pricing Recommendation

> **Enterprise Sales-Led Pricing** — Media & Entertainment has low-to-mid tech maturity and typically requires high-touch sales engagement. The avg deal cycle is 60-120 days for mid-market, which supports a consultative sales model.

### Risk #1: Competitive Response

> **Probability: High | Impact: High**
> Established players (FreeWheel, Xandr, Google Ad Manager) may respond aggressively. *Mitigation: Focus on a specific niche where incumbents are weakest. Win on speed and service, not price.*

---

## ✨ Features

- **7 verticals** — Media/Entertainment, Sports, FinTech, Healthcare, Retail/CPG, Education, SaaS/Tech
- **10 channels** — Content Marketing, Paid Search, Paid Social, Events, Outbound Sales, Partnerships, Webinars, PLG, ABM, Community
- **3 budget tiers** — Each tier adjusts channel selection, headcount assumptions, and scaling strategy
- **3 timelines** — 3-month sprint, 6-month standard, 12-month strategic — each with phase-appropriate milestones
- **Adaptive pricing** — Recommends freemium, enterprise, or usage-based based on vertical buyer maturity
- **Exportable plans** — Download as .txt for team distribution or board presentations
- **Real buyer personas** — Each vertical includes 3 buyer personas with titles, roles, pain points, and influence levels

---

## 🏗️ Architecture

```mermaid
flowchart TB
    subgraph Data["Data Layer"]
        VERT["verticals.py\n7 vertical definitions"]
        CHAN["channels.py\n10 channel definitions"]
    end

    subgraph Engine["Planning Engine"]
        PLAN["planner.py\nGTM plan generator"]
        ICP["ICP Generator"]
        CH_STRAT["Channel Strategist"]
        MSG["Messaging Builder"]
        PRICE["Pricing Advisor"]
        TIME["Timeline Planner"]
        KPI["KPI Calculator"]
        RISK["Risk Assessor"]
        PLAN --> ICP
        PLAN --> CH_STRAT
        PLAN --> MSG
        PLAN --> PRICE
        PLAN --> TIME
        PLAN --> KPI
        PLAN --> RISK
    end

    subgraph App["Application Layer"]
        STREAMLIT["app.py — Streamlit UI"]
        INPUT["Input Panel\nProduct + Vertical + Budget + Timeline"]
        OUTPUT["Generated Plan\n7 Sections"]
        EXPORT["Export\nDownloadable .txt"]
        STREAMLIT --> INPUT
        STREAMLIT --> OUTPUT
        STREAMLIT --> EXPORT
    end

    VERT --> PLAN
    CHAN --> PLAN
    PLAN --> STREAMLIT

    style Data fill:#E8F4FD,stroke:#4A90D9,color:#333
    style Engine fill:#F0E8FD,stroke:#7B68EE,color:#333
    style App fill:#E8FDE8,stroke:#50C878,color:#333
```

---

## 🚀 Quick Start

```bash
# One-command setup: creates venv, installs deps, launches app
chmod +x run.sh && ./run.sh
```

Or step by step:

```bash
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
streamlit run app.py               # Launch at localhost:8501
```

---

## 🗂️ Project Structure

```
gtm-strategy-builder/
├── app.py                        # Streamlit application (input panel + 7-section output)
├── data/
│   ├── verticals.py              # 7 vertical market definitions
│   ├── channels.py               # 10 GTM channel definitions with effectiveness ratings
│   └── __init__.py
├── engine/
│   ├── planner.py                # GTM plan generation engine
│   └── __init__.py
├── requirements.txt
├── run.sh                        # One-command setup & launch script
└── README.md
```

---

## 🛠️ Tech Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Frontend** | Streamlit | Interactive plan builder UI |
| **Data** | Python dicts | Vertical and channel definitions (no DB needed) |
| **Engine** | Pure Python | Plan generation logic with structured output |
| **Export** | Built-in | Downloadable text file for team distribution |

---

## 💼 Why This Matters for Sales Teams

**For VPs of Sales expanding into new verticals:** Stop guessing which channels will work and how to price for an unfamiliar market. Get a structured plan grounded in vertical-specific data — buyer behavior, competitive landscape, budget cycles — in minutes instead of weeks.

**For Sales Leaders building account plans:** Use the ICP and buyer persona output as the foundation for your territory plan. Know exactly who to target, what pain points to lead with, and which buying signals to watch for.

**For Revenue Operations planning capacity:** Use the KPI dashboard targets to build bottoms-up revenue models. The phase-specific metrics give you the inputs you need for headcount planning, budget allocation, and forecast modeling.

**For Founders entering B2B sales:** Get an enterprise-grade GTM plan without hiring a VP of Marketing first. The tool captures the strategic thinking that typically costs $200K+ in consulting fees.

---

## 👤 About the Author

**CJ Fleming** — Media sales leader with 15+ years of experience across linear TV, digital video, and emerging platforms. Columbia University AI certification. This project codifies the GTM planning process I've executed dozens of times — entering new verticals, launching products, and building pipeline from scratch.

After building GTM plans in slide decks for 15 years, I built the tool that generates them from structured data instead of gut instinct.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-CJ_Fleming-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/cjfleming)
[![GitHub](https://img.shields.io/badge/GitHub-cjf--iii-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/cjf-iii)
[![Email](https://img.shields.io/badge/Email-cj@cjfleming.com-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:cj@cjfleming.com)
