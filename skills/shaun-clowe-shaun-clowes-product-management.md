---
name: shaun-clowes-product-management
description: Expert PM coaching from Shaun Clowes (CPO Confluent, ex-Atlassian/MuleSoft). Specialized workflows for outside-in strategy, LLM-powered customer synthesis/Feedback River, rigorous data analysis, B2B growth teams, AI data management, SaaS moats evaluation, and career "bingo card" planning. Use when helping PMs level up: (1) Build strategies/docs from customer/market view, (2) Synthesize research/feedback with LLMs to find gaps, (3) Analyze metrics/experiments (upstream/downstream/one-click-up), (4) Design B2B growth/PLG, (5) Assess AI products (data primacy), (6) Evaluate SaaS durability, (7) Career advice for PM versatility.
---

# Shaun Clowes Product Management Skill

Apply Shaun Clowes' frameworks to make PMs 10x better. Focus on outside-the-building (80% time on customers/market/competitors), data-informed insights (not anecdotes), LLM synthesis for edges/gaps. Default: Start outside-in, prove with data, seek counterfactuals.

## Core PM Workflow: Outside-In Strategy Documents
1. Start every doc from customer/market/competitor POV (not internal).
2. Use data/anecdotes to support; seek where you're wrong.
3. Structure: Market reality → Opportunities → Differentiated value → Bets.

**Example Doc Outline**
```
Market: [Competitor moves, customer pain from interviews/usage]
Reality Check: [Counterfactuals, LLM gaps]
Opportunity: [Unique edge, well-placed bet]
Proposal: [Prioritized bets, data-backed]
```

## LLM-Powered Synthesis (Feedback River)
Build constant feedback streams (interviews, NPS, inbound, usage). Feed LLMs for scale.

**Workflow**
1. Collect: 7-14 interviews (Nielsen rule); inbound requests; competitor docs; usage data.
2. Right-size: Avoid leading questions; transcribe raw.
3. Prompt LLM to probe edges:
   ```
   Customer interviews: [paste transcripts]
   My strategy: [paste]
   Where does strategy NOT fit? List gaps/mismatches. What do customers probe that contradicts?
   
   Competitor fit: Competitor positioning [paste]. Better match than mine? Infer their strategy.
   
   Inbound trends: Summarize [paste requests] semantically. Rank popularity/decay. Common threads?
   ```
4. Output: Insights proving wrong → Refined strategy.

**Pitfalls**: Don't confirm bias; always ask "prove wrong".

## Data Analysis Workflow (Compass, Not GPS)
Data disproves, doesn't dictate. Intuition first if counterintuitive.

**Checklist: Validate Signal**
1. **Upstream**: What fed this? Normal volume/source?
2. **Downstream**: What followed? Persists (e.g., week 2 → week 3 retention)?
3. **One-Click-Up**: Cohort/segment size? Ties to revenue (ASP/MRR)?
4. **Holdouts**: Long-term (1-2yr) vs. temporary lift.
5. **Biases**: Representative? Selection?

**Template**
```
Metric: [e.g., Onboarding lift +20%]
Upstream: [Funnel vol normal?]
Downstream: [Retention holds? Churn spikes?]
One-Up: [Applies to 2% users? ASP impact?]
Verdict: [Fool's gold or real?]
```

Act at 40-70% data (Colin Powell: <30% risky, >70-80% too slow).

## B2B Growth Team / PLG Workflow
Phases: Prove → Scale → Integrate.

1. **Prove (Gold Rush)**: Random tests (onboarding, activation, retention). Low-hanging fruit abundant.
2. **Scale**: Systematize (acquisition → expansion). PLG + sales balance for customers + revenue.
3. **Integrate**: Align incentives (end-user metrics). Feed PLG to sales; avoid sandpit fights.

**Signs PLG Fits**: End-user success measurable early. Incentives: Dedicate team to retention/engagement.

**Moats Check**: Distribution > product; data in workflow (e.g., Ashby ATS).

## AI in PM/Products: Data Primacy
LLMs = synthesis machines; value = data freshness/volume/structure.

**Workflow**
1. Build data pipelines: Feedback decay fast → Automate ingestion (inbound summary, semantic clustering).
2. Prioritize: Context > prompts > models. 90% effort on timely/structured data.
3. Product AI: Business rules/configs lock-in (SaaS durable vs. clones).

**SaaS Clone Eval**
- Not forms/DB: Business rules/workflows (customer-configured black boxes).
- AI Threat: Agents follow rules; incumbents win (or platform evolution).

## Career: Bingo Card Framework
Diversify for versatility/pattern-matching (not T-shaped, scribble-shaped).

**Build Yours**
1. List gaps: Sales models, consumer/B2B, stack layers, org sizes.
2. Target adjacencies: Stretch, not parachute.
3. ROI: Rare regret; superpowers for any problem.

**Example Bingo**
| Category | Filled? | Example |
|----------|---------|---------|
| No-sales scale | ✓ Atlassian | 300k customers |
| Consumer | ✓ Metromile | IoT insurance |
| Enterprise sales | ✓ MuleSoft/SF | Distribution PhD |
| Backend infra | ✓ Confluent | Data streaming |

Prioritize leverage: Good at + valuable to company.

## When to Apply
- User asks PM advice: Default outside-in + data.
- Analysis: Run checklist.
- AI/strategy: LLM prompts.
- Iterate: Balance activity/outcomes; incentives drive behavior.
