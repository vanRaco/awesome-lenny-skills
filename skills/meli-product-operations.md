---
name: product-operations
description: Guides implementation and optimization of Product Operations (Product Ops) functions to enable PMs at scale. Use for: (1) Assessing need/maturity and creating rollout plans, (2) Prioritizing/activating the 3 pillars (Business/Data Insights, Customer/Market Insights, Process/Practices), (3) Hiring first Product Ops roles, (4) Defining boundaries with PM/project mgmt, (5) Scaling lean teams via shared services. Trigger when users ask about building Product Ops, freeing PMs from ops work (e.g., data/SQL, research setup, roadmap standardization), or improving product team efficiency at scale (high-growth startups to enterprises).
---

# Product Operations Skill

Implements Product Ops expertise from Melissa Perri & Denise Tilles' *Product Operations: How Successful Companies Build Better Products at Scale*. Product Ops creates shared infrastructure so PMs focus 70%+ on strategy/decisions, not ops (e.g., SQL queries, interview scheduling). Differentiates from PM (owns decisions) and project mgmt (no timelines/enforcement). Aim for lean shared services (1 person starts; not 1:1 or 1:100 PM ratio). Reports to CPO/VP Product.

## Quick Assessment Workflow
When triggered, run this to scope:

1. **Pain signals**: PMs spend >30% time on data harvesting/SQL, customer sourcing, process fights (e.g., roadmap templates). Leaders lack portfolio visibility/strategy insights.
2. **Company stage**:
   | Stage | Priority Pillar | Why |
   |-------|-----------------|-----|
   | High-growth | Business/Data Insights | Monitor product health (e.g., ARR by segment/feature). |
   | Enterprise/Transformation | Process/Practices | Standardize ops model, roadmaps, governance. |
   | Mid-scale | Customer/Market Insights | Aggregate qual data from sales/support/research. |
3. **Output plan**: Recommend 1 pillar to start; estimate team size (1-3 initially); timeline (quick wins in weeks).

Example: "PMs fighting Jira for data? Start with Data Insights: Hire analyst for dashboards."

## 3 Pillars: Activation Checklists
Focus on one pillar first. Build repeatable systems/tools.

### 1. Business & Data Insights (Quantitative)
Enable product-lens metrics (e.g., ARR by feature/segment, adoption/churn correlations).
- [ ] Connect BI/data science (Looker/Tableau/Amplitude); avoid PMs querying CFO.
- [ ] Build dashboards: Standard (ARR, retention); Custom (product health by segment).
- [ ] Surface trends/opportunities to leaders/PMs.
- [ ] Self-serve ad hoc via BI (no raw SQL).

**Procedure**: PM/CPO specifies needs → Ops pulls/views data → Automate repeats.
Example (Athenahealth): Embedded analysts per director (5-8 teams) for ad-hoc until instrumentation complete.

### 2. Customer & Market Insights (Qualitative)
Aggregate/distribute research; source participants; pull from sales/support.
- [ ] Build findings database (Dovetail or custom); query past interviews.
- [ ] Participant pool: Opt-in DB for betas/alphas/interviews.
- [ ] Synthesize sales/support tickets (Salesforce) into PM briefs.
- [ ] Toolkit: Train/certify on research; compliance gates.

**Procedure**: Centralize scattered docs → Tag/query → PMs act (Ops enables, doesn't interpret/decide).
Example (Fidelity/Jen Cardello): Research Ops certifies PMs; levels for compliance; tools/prototyping DB.

### 3. Process & Practices (Governance/Ops Model)
Standardize for transparency/alignment (e.g., roadmaps, OKRs, GTM).
- [ ] Portfolio tool (Dragonboat; not Jira); roll-up epics to strategy.
- [ ] Templates/cadence: Roadmaps, QBRs, board slides.
- [ ] Cross-functional: GTM coordination, silo-breaking (sales/product).
- [ ] Coach PMs; audit alignment.

**Procedure**: Audit pains → Roll out 1 process (e.g., roadmap template) → Train → Iterate.
Example: VP Product Ops at Athenahealth standardized Jira epics/portfolio for CEO visibility.

## Rollout Workflow (Yellow Brick Road)
Step-by-step for first hire/team:

1. **Listen (1-2 weeks)**: Tour PMs/leaders; map pains to pillars (Amplitude case: Shintaro Matsui).
2. **Prioritize quick win**: 1 pillar, 1 person; set expectations (above/below line).
3. **Hire/allocate**: See hiring guide; demo value (e.g., dashboard in days).
4. **Scale lean**: Shared services → Automate/instrument → Add pillar experts (2-3 total).
5. **Measure**: PM time freed (% strategic); leader insights gained; outcomes improved.
6. **Iterate**: Reassess quarterly; productize ops (software over people).

| Milestone | Action | Success Metric |
|-----------|--------|----------------|
| Week 1 | Listening tour | Top 3 pains identified |
| Month 1 | Quick win (e.g., dashboard) | 80% PMs using |
| Quarter 1 | Full pillar | PM ops time <20% |

## Hiring Guide
Start with 1: High leverage from ex-analyst/PM/researcher. VP Product Ops if scaling.

| Pillar | Ideal Background | Key Traits | Interview Qs |
|--------|------------------|------------|--------------|
| Data Insights | Data analyst/BI/consultant (McKinsey) | Data storytelling, BI tools | "Surface a product insight from messy data?" "Process you systematized?" |
| Customer Insights | User research/UX/Research Ops | Systems-building, compliance | "Build participant DB?" "Synthesize sales feedback?" |
| Process | Ex-PM, high EQ | Change mgmt, product knowledge | "Roll out roadmap standard?" "Changed your mind on big decision?" "Time you failed/learned?" |

**Tips**: Internal realloc (PMs opting out); coach if time; experienced for speed. Not agile coaches (focus product, not Scrum).

## PM Boundaries
PM retains:
- Strategy/vision/prioritization/resource allocation.
- Decisions/trade-offs/hard convos/GTM inputs.
Ops: Informs/enables (e.g., data/customers/processes); no "build this" or dev monitoring.

## Tools & References
- Analytics: Amplitude, Looker/Tableau.
- Research: Dovetail.
- Portfolio: Dragonboat.
- Avoid: Jira for execs.

For deep dives: Review book case studies (Athenahealth: 360 PMs → VP Ops + analysts; Blake Samic: Uber/Stripe/OpenAI).

Apply: Tailor to user context; output plan/checklist; iterate on feedback.
