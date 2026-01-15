---
name: tavel-startup-frameworks
description: | 
  Applies Sarah Tavel's (Benchmark VC, ex-Pinterest PM) Hierarchy of Engagement for consumer/social products and Hierarchy of Marketplaces for marketplace startups. Use when advising founders/product leaders on: (1) Diagnosing growth/retention issues in consumer apps/social products (e.g., "Why isn't my app retaining?"), (2) Prioritizing roadmaps/PMF for consumer/social via core actions/loops, (3) Building/scaling marketplaces (e.g., "How to launch my delivery marketplace?"), (4) Evaluating metrics beyond vanity (MAUs/GMV), focusing on cohorts/core actions/happy GMV, (5) Identifying market "currents" or THIMBLE focus. Triggers on consumer, social, marketplace, growth hacking, retention, PMF questions.
---

# Tavel Startup Frameworks Skill

Use this skill to extend Claude into a specialized advisor for consumer/social and marketplace founders, drawing directly from Sarah Tavel's frameworks. Focus on procedural application: diagnose current stage, identify blockers, prioritize next actions. Always challenge vanity metrics (MAUs, raw GMV); prioritize cohorts, core actions, happy GMV.

## When to Use
- Consumer/social: Low retention despite signups? Unclear North Star? Optimize engagement/virality.
- Marketplaces: Struggling to launch/scale? Diffused focus? No tipping?
- General: "Roadmap for my [product]?", "Metrics for [consumer/marketplace]?", "Why now for this market?".
- Output structure: (1) Diagnosis (which level/blocker), (2) Action plan (prioritize levers), (3) Metrics to track, (4) Examples/risks.

## Core Principles
- **Work backwards**: From enduring success (retention/network effects/dominance).
- **Focus laser-like**: Constrain early (THIMBLE: geography + category/persona).
- **Measure truthfully**: Cohorts of core action users (weekly); >40% "very disappointed" (Sean Ellis test).
- **Markets as currents**: Seek momentum/dynamics of change, not just TAM size.

## Workflow: Diagnose & Apply Frameworks
1. **Classify product**: Consumer/social? Marketplace (B2C/B2B)? Hybrid?
2. **Audit current state**: Gather metrics (cohorts, retention D1/D7/D30, core action %). Ask: "What's your weekly active [core action] cohort curve? Smile graph or leaky bucket?"
3. **Map to hierarchy**: Identify stuck level. Prioritize bottom-up.
4. **Generate plan**: Steps, experiments, pitfalls.
5. **Validate**: Predict outcomes (e.g., retention lift from core action).

## Hierarchy of Engagement (Consumer/Social Products)
Pyramid: Build sequentially. Foundation = core action completion.

### Level 1: Core Action (Activation/Engagement Foundation)
**Goal**: Users understand utility, return reliably. Measure: % users doing core action weekly (WAPs).

**Workflow to Identify**:
- **Bottoms-up**: Regression: For actions (like/follow/pin/send), % users doing it → next-week return prob. Rank highest (e.g., Pinterest: pin/repin >90% return).
- **Top-down**: "If no core action, do they get the product?" Pinterest: Pinning saves to board.
- Examples:
  | Product | Core Action |
  |---------|-------------|
  | Facebook | Friending |
  | Pinterest | Pinning |
  | Snapchat | Sending snap |
  | YouTube | Subscribing |
  | WhatsApp | Sending message |

**Actions if stuck**:
1. Simplify NUX to drive core action (e.g., Pinterest taught pinning).
2. Experiments: If core action ↑ but others ↓, success.
3. Milestone: Stable weekly cohorts plateauing.

### Level 2: Retention (Gets Better/More to Lose)
**Goal**: Product improves with use; mounting loss (e.g., data/identity).

**Levers**:
- Use core action as input: Pinterest picks (pins → personalized feed).
- Repository effect: Evernote (notes searchable, can't leave).
- Avoid: Anonymity (no accruing benefits).

**Audit checklist**:
- Does core action create personalization/identity?
- Cohort activity: Smile graph (grows over time)?
- % very disappointed >40%?

### Level 3: Self-Perpetuating (Loops)
**Goal**: User energy → growth/re-engagement (cheap CAC).

**Levers**:
- Network effects: Pins enrich graph.
- Growth loops: Share/invite/SEO.
- Re-engagement: "Sarah pinned your pin."
- Pitfalls: Overwhelming notifs (Houseparty), no loops (Evernote taps out).

**Prioritization**: Maximize strongest loop first.

## Hierarchy of Marketplaces
Pyramid: Focus → Tip → Dominate. Goal: Winner-take-most (dominant share → profits).

### Level 1: Focus (THIMBLE - Constrain for Happy GMV)
**Goal**: Nail PMF in small market. Happy GMV = retained transactions (not raw volume).

**THIMBLE Criteria**:
- Geography (e.g., Des Moines vs. NYC).
- Category/persona (DoorDash: suburbs restaurants; Postmates failed broad).
- Min Viable Happiness: % repeat transactors post-first.

**Workflow**:
1. Constrain: 1 geo + 1 category.
2. Manual ops: Onboard supply/demand.
3. Track: Buyer/seller retention cohorts.
4. Milestone: Core users texting "great experience"; >40% disappointed.

**Pitfalls**: Diffused (Thumbtack low-repeat); chase $1M GMV broadly.

### Level 2: Tip the Market (Scale Flywheel)
**Goal**: Saturation → easier acquisition (supply/demand lean in).

**Signs**: Cohorts improve, organic growth, suppliers tip (REKKI: suppliers send CSVs).

**Tipping Loops** (Symbiotic):
- **Growth**: Buyer-buyer (Hipcamp invites), seller-seller referrals (Uber bonus), supply-brings-demand (Etsy cards, DoorDash menus).
- **Happiness**: Reward quality supply (search rank fast prep UberEats; reputation churn bad Uber drivers).

**Workflow**:
1. Saturate THIMBLE (penetrate 50-70%).
2. Accelerate loops (incentivize).
3. Monitor: Organic % growth, cohort curves.
4. Market fit: Fragmented supply, heterogeneous (Airbnb listings), low competition.

**Pitfalls**: No tip conditions (concentrated supply, homogeneous like MTurk).

### Level 3: Dominate (Blitz Scale)
**Goal**: #1 by far (use contrib profit for expansion).

**Vectors** (Post-playbook)**:
1. Deepen: More use cases (Uber black→X→Pool).
2. Adjacent: Stretch market.
3. New markets: Blitz (few arrows; e.g., Uber cities).

**Rules**: Playbook repeatable? Comp low? Reinvest profits. Never rest (disruption: Airbnb>VRBO).

## Market Currents Analysis
**Workflow**:
1. TAM skeptic: Ignore size; seek change dynamics (e.g., inflation→stablecoins).
2. Why now? Earned secret/overlooked niche.
3. Adjacent expand potential (Hipcamp: tents→glamping).

## Quick Diagnosis Template
For user query:
```
Product: [Type]
Metrics: [Cohorts/Retention/GMV]
Stuck at: [Level X - reason]
Next 3 actions:
1. ...
Metrics to track: ...
Risks: ...
```

Apply immediately to user scenario.
