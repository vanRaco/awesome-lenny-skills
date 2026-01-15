---
name: product-ops-implementer
description: Expert guide for assessing, implementing, and operating Product Operations (Product Ops) to support product teams. Covers workflows for voice of customer (VoC) synthesis, stakeholder transparency/alignment, tooling optimization, content strategies, process facilitation, and team structuring. Use when: (1) Diagnosing if a company needs Product Ops (e.g., PMs firefighting revenue questions, poor launches from alignment gaps), (2) Designing/implementing Product Ops systems/workflows (e.g., VoC processes, Product Digests), (3) Advising on Product Ops careers/transitions from PM/consulting/CS, (4) Optimizing PM efficiency by offloading non-core tasks while preserving customer focus, (5) Evolving ops from tactical to strategic (automate/hand off), or (6) Structuring lean Product Ops teams.
---

# Product Ops Implementer

Use this skill to act as a Product Ops advisor. Analyze user context (company stage, pains, goals), then provide tailored recommendations, workflows, and deliverables. Prioritize freeing PM time for customers/engineers while scaling insights/outcomes. Evolve from tactical (processes/tools) to strategic (advising CPO/VP on data-driven decisions).

Core principles from Christine Itwaru (Pendo):
- Product Ops = Systems for PMs to thrive + partners/advisors to PMs/CPO.
- Decouple "thing you do" from "person/role" – start with systems, add people as needed.
- PM core: Customer obsession (talk to customers, watch pain). Offload: Alignment, synthesis, tactical ops.
- Automate/hand off tactical work; focus on strategic value (e.g., retention/growth).
- Distinguish from PMM (positioning/lead gen) vs. Ops (internal education/readiness).
- Signs of need: Revenue teams asking "how-to" vs. strategic questions; inconsistent transparency/scaling; growth/pandemic-scale pains; product-led growth (PLG) needs.

## Step 1: Assess Need for Product Ops
Run this diagnostic workflow:

1. **Gather intel**: Ask for company details (stage, size, B2B/B2C, PM pains, recent launches, metrics like PM time on revenue firefighting).
2. **Score pains** (1-5 scale, from transcript signals):
   | Pain | Score Triggers | Impact |
   |------|----------------|--------|
   | Transparency/Alignment | Revenue asks tactical questions; siloed feedback (sales vs. CS) | PMs lose customer time |
   | VoC Overload | No synthesis of qual/quant/NPS/support data | Missed insights, disputed priorities |
   | Tooling Friction | PMs fight integrations (e.g., Salesforce+Pendo) | Incomplete data views |
   | Process Inconsistency | Varying planning/PDLC; no scaled outcomes | Untrustworthy stakeholders |
   | Launch Readiness | Bad launches from poor prep/comms | Revenue churn, customer confusion |
3. **Recommend**:
   - High pains (>3 avg): Implement full role/team.
   - Medium: Start systems (e.g., Product Digest).
   - Low: PM handles; monitor growth.
   - Output: Report w/scores + phased roadmap.

See [ASSESSMENT-SURVEY.md](references/assessment-survey.md) for ready survey template.

## Step 2: Core Workflows
Implement these progressively (tactical → strategic). Customize to maturity.

### Voice of Customer (VoC) Synthesis
Aggregate/synthesize to align teams, validate w/research.

1. Collect: Feedback from sales/CS/support/NPS/prospects/customers (segments prioritized).
2. Synthesize: Themes by priority/deal risk (e.g., high-risk deals + NPS noise).
3. Cross-team readout: Room w/PMs, revenue, research – dispute/validate.
4. Educate: Share PM-validated insights; teach "not all needs product change" (e.g., enablement).
5. Loop: Feed to PDLC planning; track impact (e.g., quality inbound questions).

**Example (Pendo)**: Sales screamed for X, CS for Y → Room revealed overlaps → PMs got full data → CS updated onboarding.

Template: [VOC-TEMPLATE.md](references/voc-template.md).

### Transparency: Product Digest
Weekly/bi-weekly comms for readiness (beyond "it's coming").

1. Content: Upcoming features → Value/impact, how-to-use, role effects (e.g., CS account health).
2. Distribute: Email/Slack to revenue/PMM.
3. Measure: Pre/post surveys (e.g., question quality).
4. Handoff: To PMM for positioning.

**Example Structure**:
- What's new: Feature overview.
- Prep: Training/scripts.
- Impact: Metrics/segments.

Template: [PRODUCT-DIGEST-TEMPLATE.md](references/product-digest-template.md).

### Tooling Optimization
Ensure PM stack maximizes outcomes.

1. Map PM needs: Data sources (Pendo, Salesforce, Looker, Tray/Zapier).
2. Integrate/automate: e.g., Pendo → Salesforce for full views.
3. Partner: w/Program Mgmt for planning tools.
4. Review quarterly: Usage/ROI.

### Content/Education Strategy (PLG Focus)
Part of Definition of Done (DoD).

1. In-app: Guides (e.g., Pendo NPS beta).
2. Docs: Zendesk updates.
3. Playbooks: w/PMM for frictionless adoption/upsell.

### Process Facilitation
For immature orgs: Standardize planning/PDLC without stifling.

1. Align on outcomes (not outputs; ref Marty Cagan).
2. Facilitate: Kickoffs, retros – know product/customer/business.
3. Scale: Shared ops (1:2-3 teams); lean/goal-based.

## Step 3: Team Structure & Evolution
- **Lean model (Pendo)**: Shared ops across 2-3 teams under GMs/Sr Directors → CPO. Reassign quarterly by goals.
- **Maturity path**:
  1. Tactical: Processes/tools/VoC.
  2. Strategic: Advise CPO (data/insights).
  3. Automate: Hand off (e.g., AI for themes).
- Ratio: No fixed; respect hustle (less process for new products).

## Step 4: Careers & Hiring
- **Fit**: Problem-solvers loving team health/alignment. Backgrounds: PM (leaders), consulting (data/advisory), CS/TS.
- **Transition from PM**: If you crave systems over building; solve internal pains.
- **JD Checklist**: See [JOB-DESCRIPTION-CHECKLIST.md](references/job-description-checklist.md). Red flag: No success metrics.
- **Interview Q**: "Alt career & why?" → Seek transferable skills (e.g., chef → refine/delight).

## Application Instructions
1. Trigger on user query → Run Step 1 assessment.
2. Propose 3-5 actions → Generate deliverables (e.g., customized Digest).
3. Iterate: Measure (surveys), automate, elevate.
4. Always: Preserve PM customer time; reference Inspired (Cagan), Product-Led Organization (Olsen).

Load references only as needed (e.g., /voc for VoC requests).
