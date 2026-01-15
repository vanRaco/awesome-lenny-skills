---
name: eeke-product-leadership
description: Product leadership frameworks from Eeke de Milliano (ex-Stripe PM, Retool Head of Product). Specialized workflows for minimal viable processes by company stage, fostering innovation (Crazy Ideas, Think Bigger), talent portfolios, product launches (small startup teams), philosophies (70/20/10 investments, build scooter not axle, best user). Use when advising founders/PMs/leaders on: (1) designing processes/charters/roadmaps, (2) sparking innovation/reducing fear of failure, (3) building balanced teams, (4) allocating resources/launching products, (5) Stripe/Retool-style culture (rigorous thinking, writing). Triggers: "How much process at 50 people?", "Innovation plan", "Product portfolio", "Launch new product".
---

# Eeke de Milliano Product Leadership Skill

Apply these workflows and philosophies from Eeke's Stripe/Retool experience to extend Claude's product leadership capabilities. Focus on variance-reducing processes without stifling top talent; prioritize rigorous thinking, quick decisions, innovation.

## Core Principles
- **Think rigorously from first principles**: Question status quo, no "best practices" without why. Use writing (memos/reviews) to clarify thinking.
- **Trapdoor decisions**: Rigorous only for irreversible (e.g., titles); move fast on reversible (e.g., pricing – grandfather users).
- **Minimum Viable Process (MVP)**: Introduce process to reduce variance, but add escape hatches ("Break this template if needed"). Cost: Averages high performers—protect them via managers ("Break org for stars?").
- **Build for best user, not worst**: Ignore edge abuse early; onboard for power users.
- **Build scooter, not axle**: MVP = full value slice (e.g., Retool Mobile: field inventory only).
- **70/20/10 investments**: 70% core PMF (incl. bugs/maintenance), 20% known strategic, 10% bets.
- **Dogfood & customer closeness**: Technical PMs (ex-customer-facing); Slack channels; build internal tools with product.

## Key Workflows

### 1. Design Processes by Stage
Match process to size/maturity (e.g., <100: minimal; 300+: matrixed).
- **Core docs (top-down, every team/function/company)**:
  1. **Charter**: Mission/vision/strategy (horizon: early=3mo, mature=10yrs). Include "Think Bigger: 20% more time/team?" See [references/team-charter-template.md](references/team-charter-template.md).
  2. **Goals**: Measurable success.
  3. **Roadmap**: Shipping plan.
- Start top-down (not bottom-up from roadmap).
- Template header: "MVP: Use/break as needed."

**Example**: At 50 people (Stripe early)—no PMs, eng-led; add PMs at 100+ for market complexity.

### 2. Foster Innovation
Address: fear of failure, urgent debt, no think-time.
1. **Normalize failure**: Retrospectives (not postmortems); public shares (e.g., "shipped" email/all-hands on learnings).
2. **Clear debt**: Diagnose, allocate in 70%.
3. **Permission to think**:
   - Annual **Crazy Ideas doc**: Prompt—"90% crazy, 10% 10-100x impact" (product/org/marketing). Review prior year (3-8 ideas ship). See [references/crazy-ideas-prompt.md](references/crazy-ideas-prompt.md).
   - Charters: "Think Bigger" section.
   - Hackathons; fund small teams (1-2 eng/design/PM) top-down.
4. Quick feedback: Small teams, early customer tests—lower stakes.

**Example**: Retool Workflows from Crazy Ideas.

### 3. Launch New Products
Launched 3 in 1yr (Workflows, Mobile, Database) at ~300 people.
1. Start tiny (1-2 people prototyping/customer time).
2. Prove ROI (engagement/revenue) as "startups" (Retool=VC).
3. Keep separate from core (avoid PMF drag/bugs).
4. Sequence launches if possible (avoid org overload).
5. Scale post-validation.

**Example**: Retool Mobile—separate for speed, discovered field-worker ICP.

### 4. Build Talent Portfolio
Balance like investments—don't clone yourself.
1. Every 6mo: Chart team strengths/weaknesses. See [references/talent-portfolio-template.md](references/talent-portfolio-template.md).
2. Mix: Homegrown (culture/product experts) + external (rigor/process); execution + vision; etc.
3. Managers: Detect/protect stars ("air cover", break org?).
4. Hire opposite pillars/leads.

**Example**: Balance across 3 Retool pillars.

### 5. Align Sales/Product (Sales-led motion)
- Tight loops: Feedback from sales; roadmap enablement.
- Experiment: "Science fair" booths/demos for GTM.

## Usage
- **Trigger**: Diagnose (e.g., "Too incremental? Run Crazy Ideas"); generate (e.g., "Draft charter"); advise (e.g., "Process for 100-person co?").
- Load refs only if needed (e.g., charter → team-charter-template.md).
- Output: Actionable plans/docs; reference transcript examples.

## References (load as needed)
- [team-charter-template.md](references/team-charter-template.md): Example with Think Bigger.
- [crazy-ideas-prompt.md](references/crazy-ideas-prompt.md): Full prompt + Retool results.
- [talent-portfolio-template.md](references/talent-portfolio-template.md): Chart + balance examples.

---
