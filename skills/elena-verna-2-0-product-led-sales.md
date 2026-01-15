---
name: product-led-sales
description: Specialized workflows and frameworks for implementing Product-Led Sales (PLS) in B2B SaaS. PLS uses product usage to qualify accounts (PQAs) and generate pipeline for sales to close enterprise deals (> $15k ACV), bridging PLG (self-serve individual/team) and SLG (top-down). Use when users ask to: (1) Assess PLS fit and transition from PLG/SLG, (2) Define/optimize PQAs/PQLs/MQLs, (3) Build PLS motions (data, signals, pilots), (4) Set product-sales-marketing collaboration/KPIs, (5) Avoid pitfalls, benchmark metrics, or analyze go-to-market strategies scaling to mid-market/enterprise (200+ employees).
---

# Product-Led Sales (PLS) Implementation

PLS drives product usage to create sales pipeline. Product acquires/activates users, qualifies accounts via signals (PQAs), sales closes enterprise value. Key: Product owns pipeline accountability.

## When to Use PLS
- **From PLG**: Going upmarket (>$15k ACV, 200+ emp ICP); organic hand-raisers plateau.
- **From SLG**: Add self-serve (downmarket, value-first); fixed sales costs don't scale.
- **Not for**: Prosumer/freelancer tools (<$10k self-serve cap).

**Escalator Framework**:
1. **Individual**: Job-to-be-done (e.g., Amplitude: personal insights).
2. **Team**: Collaboration (e.g., Miro: workshops → team boards).
3. **Enterprise**: Org value (e.g., Figma: better designs/faster cycles). Product shows 1-2; sales communicates 3.

## Core Workflow: Assess PLS Fit
1. Profile ICP: Mid-market+ (200+ emp); enterprise escalator exists.
2. Check signals: 7+ users/account? Volume/velocity spikes? Hand-raisers?
3. Benchmark usage: 12+ months to enterprise close (avg across Amplitude/Miro/Netlify).
4. Validate demand: Organic sales forms >0 before hires.

## Build PQA Model (Product-Qualified Account)
PQA: Account-level usage threshold signaling sales-readiness (vs. PQL: buyer in account; MQL: marketing-qualified buyer).

**Step-by-Step**:
1. **Manual Start (Intuition)**: List hand-raisers. Histogram: users/volume/velocity vs. non. Top signals? Involve sales for feedback.
2. **Simple Model**: Linear regression (e.g., Amplitude Compass/Mixpanel Signal). Inputs: users, events, velocity. Output: PQA score/threshold.
   ```
   Pseudocode:
   pqa_score = (users > 7 ? 30 : 0) + (events > threshold ? 40 : 0) + (velocity_change > 2x ? 30 : 0)
   if pqa_score > 70: qualify
   ```
3. **Evolve**: Test causation (analytics partner). Weekly sales rituals: "Hit/miss? Adjust weights."
4. **Target**: % engaged ICP teams → PQA (e.g., 10-20%). Product owns.

**Load References**:
- [pqa-signals.md](references/pqa-signals.md): Full signals/examples.
- [benchmarks.md](references/benchmarks.md): Conversion rates, timelines.

**PQL/MQL Integration**:
- PQL if buyer=champion (SMB).
- Else: Marketing finds buyer → attach to PQA (ABM/outbound).
- Funnel: PQA/PQL + MQL → SQL → Closed. Track attribution (usage-only, usage+MQL, MQL-only).

## Implementation Evolution (Wizard of Oz → Scale)
1. **Pilot (0 hires)**: Product/analytic builds Sheets/dashboards (Looker/Tableau/Amplitude). Attach 1 AE/SDR. Close 1-3 deals manually (founder/support).
2. **Prove ROI**: >$100k pipeline? Hire hybrid SDR/AE.
3. **Infra**: Embed in Salesforce (no switches). ETL: Product data → HubSpot → SF. Later: PLS tools (post data-sales fit).
4. **Channels**: In-app/email timing on PQA hit. Sunset if drops.

**People/Roles**:
| Function | Owns | Start With |
|----------|------|------------|
| Product | PQA target, monetization awareness | Growth PM |
| Sales | Close (usage context) | Pilot AE |
| Marketing | MQLs, buyer education | ABM |
| Analytics | Signals/causation | Data analyst |

**Product Accountability**:
- KPIs: PQA conv%, free→paid 5% (freemium)/10-15% (trial), ARPU, pricing views/surveys ("Know paid plans?").
- OKR Ex: "20% ICP → PQA Q3".
- Tactics: Feature walls (3x exposure), design reviews for all tiers.

## Signup Profiling (Must-Do)
Limit 3-4 screens:
1. Company size.
2. Department.
3. Seniority.
4. Use case.
Segment/ personalize early.

## Common Pitfalls
**Load [pitfalls.md](references/pitfalls.md)** for details/examples.

## Examples
- **Amplitude**: Events volume → data culture.
- **Miro**: Boards → innovation; signals: admin switch.
- **Figma**: Revisions → faster designs.

Always: User journey first. Sales adds value post-PQA. Iterate via sales feedback.

---
