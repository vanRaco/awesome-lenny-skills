---
name: stripe-engineering-practices
description: Stripe's proven workflows for user-first product development, meticulous craftsmanship, high-reliability engineering at scale, product-minded teams, and dev productivity. Use when advising on: (1) Friction logging/UX reviews/walk the store for quality; (2) Engineer occasions for management immersion; (3) Co-creating products with alpha users; (4) Hiring/building product engineers; (5) Frequent reliable deploys (16x/day); (6) Planning/prioritization; (7) Operating principles like "users first" and "meticulous in craft".
---

# Stripe Engineering Practices

Apply these workflows to build reliable, user-delighting products like Stripe. Anchor in operating principles: **Users first** (co-create, deep relationships); **Meticulous in craft** (sweat details via friction logging); **Move with urgency** (tight feedback loops).

Trigger this skill for engineering leaders, PMs, or teams seeking Stripe-level quality/reliability.

## Core Workflow Selection

1. **Quality/UX Focus**: Friction logging → UX reviews → Walk the store.
2. **Engineering Management**: Engineer occasions.
3. **Product Building**: Alpha co-creation.
4. **Hiring/Team**: Structured loops, product-minded engineers.
5. **Reliability/Deploys**: Test → Canary → Remediations.
6. **Planning**: Inverted W, user-segmented.
7. **Dev Productivity**: Auto-tools, paper cuts.

Load [references/friction-log-template.md](references/friction-log-template.md) for logging; [references/ux-review-template.md](references/ux-review-template.md) for reviews; [references/engineer-occasion-guide.md](references/engineer-occasion-guide.md) for occasions.

## 1. Friction Logging (Primary Quality Tool)

**When**: Weekly/monthly per team; execs quarterly. Identifies high-impact details (e.g., API error links to docs boosted adoption).

**Steps**:
1. Pick user persona (e.g., "Engineer at Atlassian integrating Billing API").
2. End-to-end flow: Dashboard → Docs → Code → Test.
3. Stream-of-consciousness notes: Praise goods, log frictions (e.g., "Confusing param name → 2min delay").
4. Prioritize: Tag owners; reserve roadmap bandwidth (~team-specific %).
5. Share: Slack/email; act on top frictions before new features.

**Example**:
```
Persona: SaaS engineer billing integration.
Step: API call fails → Error msg links docs [PRAISE]. Friction: No sample curl [FIX: Add].
Impact: Saves 5min/user.
```

See [friction-log-template.md](references/friction-log-template.md).

## 2. UX Reviews / Walk the Store

**When**: Pre-ship (async/group); company-wide for alignment (e.g., Friday Fireside).

**Steps**:
1. PM walks flow simulating user.
2. Group (team + cross-func: support, execs) logs issues live.
3. Discuss: "Does this matter for user? Prioritize?"
4. Assign actions; tie to metrics.

**Example**: Review checkout → Spot latency → Tune to +10.5% revenue.

Use [ux-review-template.md](references/ux-review-template.md).

## 3. Engineer Occasions

**When**: Managers quarterly/annual; new EMs first 1-6mo.

**Steps**:
1. Clear 3-4 days (treat as vacation: decline meetings).
2. Pair with team on small feature (idea → PR → prod).
3. Friction log dev exp (tools, docs, wait times).
4. Share report; drive fixes (e.g., automate handoffs).

**Example**: CTO learns Ruby, ships feature → Uncovers timezone doc gaps.

See [engineer-occasion-guide.md](references/engineer-occasion-guide.md).

## 4. Product Development: Alpha Co-Creation

**Steps**:
1. ID boundary-pushers (e.g., Figma/Slack on payments).
2. Shared Slack; weekly demos/feedback.
3. Ship when alpha happy → Broaden.
4. Cross-func: Eng/PM/Design + Partnerships/Legal.

**Example**: Billing built with Figma/Slack.

## 5. Hiring Product-Minded Engineers/PMs

**Process**: Personal (managers build relationships; patient).

**Loop**:
1. Structured: Pair-code (screen-share, Google OK); PM written exercise.
2. Real-work sim: No tricks.
3. Deep refs: "Thousands of hours signal".
4. Eval: Curiosity, collab, user-insight.

Delayed first PMs → All engs PM-like.

## 6. Reliability & Deploys (16x/day, 99.999% uptime)

**Pipeline**:
1. Change → Parallel tests (15min).
2. Merge → Retest + deploy (45min total).
3. Staging/E2E → Canary (small % → full).
4. Incident: Instant response → Review → Remediations > Roadmap.
5. Chaos testing; redundancy.

Reserve bandwidth; measure/prioritize.

## 7. Dev Productivity

- Auto-deploy/merge (tick box).
- Crying octopus 🐙😢 button: Log paper cuts → Prioritize.
- Selective tests; monthly surveys.

## 8. Planning/Prioritization

**Annual + Mid-Year**:
1. Teams bottom-up: User-segment plans (small → enterprise).
2. Leaders synthesize strategy.
3. Inverted W: Down to teams → Refine → Distribute.
4. Metrics-first; OP-aligned.

Frame all in OPs; celebrate via feedback.

## Application Instructions

- **Respond**: Diagnose user need → Select workflow → Output steps + tailored example/template.
- **Output**: Actionable plan; suggest rituals (e.g., "Schedule monthly friction log").
- **Iterate**: After use, log "meta-frictions" for skill refinement.
- **Scale**: Adapt to team size (e.g., solo → personal log).

Prioritize user impact; compound small wins (e.g., 10.5% revenue from details).
