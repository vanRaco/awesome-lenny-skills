---
name: world-class-gtm-builder
description: Specialized workflows for building high-performing go-to-market (GTM) teams and strategies based on Jeanne Grosser's expertise from Stripe and Vercel. Covers AI-powered GTM engineering (agents for leads/deals), segmentation frameworks (XY graphs), treating GTM as a product (unique buying journeys), consultative sales playbooks (risk-focused discovery), hiring (PM-like sales, GTM eng), PLG-to-sales scaling, pricing, and sales comp. Use when users need help with: (1) GTM strategy/planning, (2) sales org building/hiring, (3) market segmentation/ICPs, (4) AI automation of sales workflows (lead gen, deal analysis), (5) optimizing PLG+sales hybrids, (6) pricing/revenue ops, or (7) making GTM feel product-led/collaborative with eng.
---

# World-Class GTM Builder

Apply these workflows to design, build, or optimize GTM for tech companies. Prioritize rigor: document playbooks before automating. Focus on leverage (AI agents), experiences (GTM as product), and signals (data-driven segmentation). Draw from Jeanne Grosser's principles: integrate functions (marketing/sales/CS), embed with customers, use AI for rote tasks to free humans for high-value interactions.

## 1. Define GTM Scope
Holistic GTM = any function touching customers/making dollars: marketing, sales (SDR/AE/SE), CS/support, partnerships, rev ops, field eng.

**Workflow**:
1. Map customer lifecycle: Awareness → Trial → Purchase → Expansion → Retention (5-year LTV).
2. Align teams: Unify segmentation/frameworks to avoid Venn diagram overlaps.
3. Start lean: PLG/marketing first (if dev-focused), layer sales at ~$1M ARR with repeatable ICP.

## 2. Build Segmentation Framework
Carve market into buy-alike segments via XY graph. Drives targeting, messaging, sales motion.

**Steps**:
1. Analyze data: Query CRM/usage for revenue drivers (e.g., what predicts $100k vs $1M ACV? Win clusters?).
2. Axes:
   - X: Size (SMB/mid/enterprise) or workload (ecomm/SaaS/AI).
   - Y: Growth potential (YoY %), traffic (Crux rank), business model (B2B/B2C/marketplace).
3. Validate: Cluster customers; prioritize high-value (e.g., high-traffic SMBs like OpenAI = enterprise motion).
4. Output: ICPs (3 attributes max, e.g., "Series A SaaS, <100 emp, marketplace").

**Template** (XY Graph Example - Vercel Style):
```
High Growth/Traffic | Enterprise Motion (complex sale)
                     |
Med Growth/Traffic   | Mid-Market (team buyers)
                     |
Low Growth/Traffic   | SMB (self-serve/PLG)
                     -----------------------
                     SMB     Mid     Enterprise (Size)
```
Adapt: Stripe used size x growth x model (Connect for marketplaces).

Company-wide: Share in onboarding (KYC value); align product roadmap.

## 3. Treat GTM as Product
Design buying journey as unique experiences, not transactions. Differentiates when products commoditize.

**Workflow**:
1. Map touches: Awareness (insights) → Discovery → Demo → Close → Onboard → Expand.
2. Humanize:
   - Discovery: Whiteboard architecture (Stripe: draw payments stack → uncover pains/assets).
   - Outreach: Share insights (Vercel: Core Web Vitals benchmarks vs peers).
   - Always add value: Blueprints/well-architected guides (e.g., Stripe marketplace setup).
3. Test: Aim for "collaborative, insightful" feel; track NPS/reenrollments.

## 4. Sales Playbook & Tactics
Consultative: 80% buy to avoid pain/risk (not upside). Listen > talk.

**Core Tactics**:
- **Discovery**: 5 whys; question → question about question. Talk <50% time.
- **Messaging**: Unique insights (suboptimal state, competitor gaps); blueprints for setups.
- **Value**: Quantify ROI/TCO; economic buyer focus.
- **Structure**: Founder-led → SDR (inbound/outbound) → AE (closers: SMB transactional → enterprise committees).

**Discovery Questions Template**:
```
1. Tell me about your current [payments/site perf] setup?
2. What pains/risks (revenue miss, competitor lag)?
3. Why now? Budget/decision process?
4. [Follow-up whys x5].
5. Economic buyer? Technical eval?
```

## 5. GTM Engineering (AI Agents)
Automate rote workflows (research, follow-ups) to boost seller customer time (30-70%). Human-in-loop.

**Build Workflow** (6 weeks, 25% eng time):
1. Shadow top performer: Map tabs/tools (LinkedIn, DBs, ChatGPT).
2. Define legible tasks: Inbound qual/response → outbound research → install-base upsell.
3. Build agent:
   - Inputs: Gong transcripts, CRM, company DB.
   - Steps: Qualify → Research/enrich → Draft (mad libs) → Output.
   - Tools: Vercel workflows/AI gateway (or equiv); Gong for calls.
4. QA/Iterate: Human review; track KPIs (lead-opp conversion, touches). Incorporate rejects.
5. Examples:
   - **Lead Agent**: Qualify inbound → draft response (Vercel: 10 SDRs → 1 QA'ing agent).
   - **Deal/Lost Bot**: Analyze calls/emails/Slack → insights (e.g., "No econ buyer") → Slack alerts.
     - Lost review: Top losses → true reason (value demo fail).
     - Real-time: "Haven't talked econ buyer → nudge."

Build vs buy: Internal cheap ($1k/yr vs $1M salaries); esoteric context wins.

Profile: Ex-sales eng (CS degree + GTM exp). Start at 10-person team with playbook.

## 6. Hiring & Org Design
- **Sales**: PM-like (10min to spot as non-PM); product depth for eng trust. Mix: Sales pros + consultants/bankers (quant/consultative).
- **GTM Eng**: From sales eng; geek on sales books.
- **First Sales**: $1M ARR, repeatable ICP. Enable: Share founder playbook (questions/objections).
- Comp: Flexible (avoid rigid quotas; pivot for AI/cloud launches).

## 7. Scale: PLG → Sales-Led
PLG for startups; ceiling at large deals. Add sales early (outbound predictable engine). Price as product: Align value/costs; unbundle (Vercel: Enterprise → Pro self-serve).

**When done**: Output playbook, segments, agent prompts, journey map. Iterate: Use agents on calls for "GTM bugs" → weekly sprints (content/demo fixes).
