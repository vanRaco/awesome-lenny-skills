---
name: wise-wom-growth-engine
description: Engineering word-of-mouth growth like Wise (70% of 1M quarterly users from WOM). Specialized workflows for measuring WOM/NPS, identifying 10x levers (price/speed/ease), building conviction-led roadmaps, product marketing (reality-perception graphs), pricing cost allocation, and global-local team structures. Use when optimizing for viral/customer-led growth, analyzing surveys/NPS, planning product improvements for advocacy, low-margin scaling, or referral programs—especially for fintech/consumer products needing "blow socks off" experiences.
---

# Wise WOM Growth Engine

Transform products into WOM machines by focusing on NPS promoters (9-10s), 10x pillar improvements, and customer-led conviction. Default: Claude already knows growth basics—apply only when WOM is the goal.

## Quick Start: WOM Audit Workflow

1. **Measure current WOM**: Integrate "How did you hear about us?" (dropdown: friend/family, search, ad, etc.) into onboarding flows (post-signup interstitial). Overlay with attribution (UTM/referrers/cookies) on direct traffic. Target: >50% WOM.
2. **Run NPS survey**: Post-key action (e.g., first use), ask: "How likely to recommend (0-10)?" + open comment. Segment: 0-6 detractors, 7-8 passive, 9-10 promoters. Correlate promoters → invite/share rates.
3. **Analyze comments**: Aggregate top themes → derive 3 pillars (e.g., cheaper/faster/easier). Plot NPS vs WOM %.
4. **Score 10x potential**: For each pillar, ask: "What's theoretical ideal? (e.g., instant/0-cost/1-click)". Gap = opportunity.
5. **Roadmap**: Prioritize 1-2 "impossible" bets (2-3yr horizon). Output: Q1 goals + conviction data.

Example output:
```
WOM: 40% | NPS: 45 (20% promoters)
Pillars: Price (gap: 8x cheaper), Speed (gap: 2-day → instant)
Top bet: Lobby for eKYC license (Singapore-style).
```

## Core Workflows

### 1. NPS → Pillars Extraction
- Email/weekly share comments company-wide.
- Theme code: Frequency + promoter correlation (e.g., "too slow" in 9-10s? → speed pillar).
- Validate: Overlay NPS scores vs referral conversions (doubles 6-8→8-9→9-10).
- Goal: Conviction on 3 levers. Ignore noise (e.g., trust solved via WOM).

See [references/nps-template.md](references/nps-template.md) for survey script + analysis prompts.

### 2. 10x Roadmap Builder
Work backwards from ideal:
1. Customer ideal: "Experience previously impossible" (e.g., global bank accounts in 3 clicks).
2. Barriers: Systemic (infra/regulations) → lobby/partners (central banks, eKYC).
3. Bets: 2-3yr projects (e.g., cost-to-0.35%, instant via bonds).
4. Culture: Reward hard/unscalable starts (e.g., Singapore face-to-face → policy win).
5. Track: Pillar KPIs (e.g., avg price, time-to-complete, contact rate).

Avoid: Incremental A/B (slow); build conviction via talks/data first.

Example: Wise account → AUD details for EU biz (no fly/incorp).

### 3. Pricing Cost Allocation
For low-margin (0.65% take-rate):
1. Allocate P&L atomically: People (support/call), risk (FX/credit), partners → routes/transactions.
2. Raise heavy users (20% cause 80% cost), drop others.
3. Invest savings in eng (automate/hedge).
Pseudocode in [references/pricing-model.md](references/pricing-model.md).

### 4. Product Marketing (Reality → Perception)
Close value delta:
1. Identify unperceived wins (e.g., "saved $10" → distrust).
2. Visualize: Graphs (bank hidden fees vs Wise), animations (instant wiz).
3. Place: Success screens/emails + share buttons → 3x referrals.
4. Scale: Homepage converter, app notifications.

Example: Transfer graph → "Never bank again" reaction.

See [references/examples.md](references/examples.md) for Wise cases (graphs, mission email).

### 5. Team Structure for Global Scale
- **Global teams**: Own KPIs/vision/codebase (e.g., single onboarding flow).
- **Local teams**: Own market conv/cost, PRs to global repo → evolve domain model.
- **Squads/tribes**: Product-focused (account/business), light strategy.
- PM style: 3wk conviction (talks + quant) → ship big. One list: Customer → growth/profit.
- Incentives: Quarterly "ship impact" (pre/post, not endless tests).

## When to Use Bundled Resources
- Load [nps-template.md](references/nps-template.md) for custom surveys.
- Use [pricing-model.md](references/pricing-model.md) for models.
- Reference [examples.md](references/examples.md) for inspiration (Singapore, currency converter).

Mission align: Share authentic "why" (e.g., Wise mission email → forwards). Patience: 10x takes years; speed = pick-up time post-knockdown.
