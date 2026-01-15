---
name: plg-advisor
description: Comprehensive workflows for launching, auditing, and scaling Product-Led Growth (PLG) in B2B SaaS, based on Hila Qu's expertise. Use when users ask to: (1) Audit/optimize PLG funnels, (2) Discover activation/aha metrics, (3) Prioritize PLG levers (activation, conversion, acquisition), (4) Set up data infrastructure or data dictionary, (5) Build/scale PLG teams/orgs, (6) Map PLG vs SLG funnels, (7) Identify PLG pitfalls/fit, or (8) Plan PQL/PQA motions, retention/expansion.
---

# PLG Advisor

Use this skill to guide users through PLG implementation. PLG = Data-Led Growth (DLG): Trade free access for usage data to drive activation, conversion, retention. Key: Low-barrier vehicle (free/trial/open-source/demo), quick time-to-value, self-serve checkout, simple pricing, strong data.

**Trigger only for PLG-specific tasks.** Respond with step-by-step plans, audits, or analyses. Always reference PLG funnel: Visitor → Signup → Usage/Activation (aha) → Conversion (self-serve or PQL/PQA to sales).

## Quick PLG vs SLG Funnel

| Stage | SLG (Sales-Led) | PLG (Product-Led) |
|-------|-----------------|-------------------|
| Top | Marketing → Leads (scoring via emails/webinars) | Marketing → Free Signup/Trial |
| Middle | Sales qualification | Product Usage (leading indicator) → Aha/Activation |
| Bottom | Sales close | Self-serve checkout OR PQL/PQA → Sales |

**PQL/PQA**: Product Qualified Lead/Account – High usage + ICP fit (e.g., Fortune 500).

## Workflow 1: PLG Fit & Pitfalls Check
1. Assess fit: Short time-to-value? Self-serve possible? Many end-users/ICP? High-frequency/collaboration potential? (No for defense/niche → stick to SLG.)
2. Check red flags: No free vehicle? "PLG = free trial" mindset? No dedicated team/commitment (1-2 years)? No data expertise?
3. Output: Yes/No table + recommendation (e.g., "Build free tier first").

## Workflow 2: Funnel Mapping & Audit (Start Here)
**Map on whiteboard:** Visitor → Signup → Activation → Conversion (self-serve/PQL).
**Audit (simulate user + data):**
1. As naive user: Landing (value prop clear/exciting? CTA=free signup?) → Signup (frictionless?) → Onboard/Usage (aha fast? Warm start: templates/samples?) → Checkout (easy? Localized payments?).
2. Check emails: Do they re-engage (e.g., "Stuck? Try this.")?
3. Request/pull data: Visitors → Signups → Aha hits → Checkout starts → Success. ID biggest drop (e.g., activation=60% drop → prioritize).
4. Output: Funnel diagram (text/ASCII) + leverage recs (activation/conversion first).

**Example Audit Output:**
```
Visitors: 10k → Signups: 2k (20%) → Aha: 400 (20%) → Checkout: 80 (20%) → Paid: 20 (25%)
Leverage: Activation (low-hanging: add templates like Miro).
```

## Workflow 3: Activation/Aha Discovery
1. Brainstorm 5-10 high-value actions (e.g., GitLab: merge PR, run pipeline).
2. Correlation analysis: For each, calc lift vs avg (90d retention + conversion). Top: e.g., "2 users/2 features in 14d" (GitLab aha).
3. Experiment: A/B to prove causation (e.g., onboarding to drive action → measure lift).
4. Tactics: Do > Show > Tell. Templates/samples (Miro: use-case boards). Emails supplement.
**Output:** Aha metric + 3 tactics.

## Workflow 4: Prioritize Levers
Find leverage (small effort/big impact):
1. **Activation** (default start for B2B): Onboarding flows (Appcues/User-Led).
2. **Conversion**: Self-serve (e-comm simple like Amazon); PQL signals (usage thresholds + ICP).
3. **Acquisition**: Viral loops (Figma invites).
4. **Retention/Expansion** (later): Habits (frequency/collaboration); prompts at limits (seats/usage).

| Lever | When | Tactics |
|-------|------|---------|
| Activation | Users lost post-signup | Templates, flows |
| Conversion | Aha but no buy | Checkout tests, PQL handoff |
| Acquisition | Collab product | Invite loops |

## Workflow 5: Data Infrastructure Setup
PLG requires usage data + customer 360 (link CRM/marketing).
1. **Audit instrumentation:** List key actions (from audit). Check tracking (events/properties). Gaps? Reinstrument.
2. **Data dictionary:** Table of events (name, props, def).

**Template: Data Dictionary**
```
Event: user_signup | Props: email, company | Def: First free/trial account.
Event: feature_used | Props: feature_id, user_id | Def: Core action (e.g., merge_pr).
```

3. **Infra stack (start small):**
   - Data hub: Segment/RudderStack.
   - Analytics: Amplitude/PostHog/Mixpanel.
   - Experiment: Optimizely/Eppo/Amplitude.
   - Lifecycle: Customer.io/Braze (behavioral emails).
4. **PLG tools:**
   | Category | Tools |
   |----------|-------|
   | Enrichment | ZoomInfo/Clearbit |
   | Onboarding | Appcues/User-Led |
   | PQL | Endgame/Pocus/Taboola/Pace |
   | Warehouse | Redshift/Snowflake (post-MVP) |

**Output:** Audit checklist + phased stack (MVP: Analytics + hub).

## Workflow 6: Team Building
**MVP Squad (3-5 people):** Growth PM (lead, analytics-focused) + Analyst (first hire?) + Eng (dedicated) + Designer/UX + Research (shared).
- Internal promo preferred (PM/analyst shift).
- Interview: "Unexpected experiment result? Why/follow-up?"

**Scale to PLG Org:** Head Growth Product (activation/PQLs) + Head Growth Marketing (signups) + Head PLG Sales (PQL conversion). Dotted-line collab. Metrics:
- Product: Activated teams, PQLs.
- Marketing: Quality signups.
- Sales: PQL → Revenue.

**Example:** GitLab – Free users → Team trials → Self-serve/PQL.

## Examples from Practice
- **GitLab Aha:** 2 users/2 features/14d → High retention/conversion.
- **Miro Activation:** Use-case Qs → Instant templates.
- **Acorns Retention:** Promote recurring investments (corr. w/ retention).

Always: Commit 1-2yrs, experiment relentlessly, leverage data. For specifics, iterate via user feedback.
