---
name: plg-growth-playbook-snyk
description: Product-led growth (PLG) playbook from Snyk's scaling to $8.6B valuation: map/optimize growth loops (micro/macro), build cross-functional growth teams, define activation metrics, design freemium/trials, run learnings reviews, craft vision/mission. Use for B2B SaaS PLG strategies (esp. dev tools/freemium/community-led): analyze funnels/loops, structure growth orgs, prioritize constraints, activate users, evolve self-serve to PLS.
---

# PLG Growth Playbook (Snyk)

Apply this playbook to design, analyze, or optimize PLG for B2B SaaS. Focus on developer tools/freemium motions. Extract from Ben Williams (Snyk VP Product) insights: narrow early focus, loops for acquisition/retention, cross-functional teams, data-driven activation.

## 1. Map Growth Loops
Identify constraints to prioritize. Document qualitatively, quantify for focus.

**Steps:**
1. List user journey stages: acquire → activate → retain → monetize → expand.
2. Identify micro-loops (e.g., GitHub PR fixes: scan → PR → teammate signs up) and macro-loops (e.g., content → search → signup).
3. Diagram connections (use text/Mermaid):
   ```
   Acquire (SEO Advisor pages) → Activate (scan repo) → Loop: PR fix → Teammate signup
   ```
4. Quantify: Track inputs/outputs/conversions (e.g., Amplitude). Find biggest constraint (e.g., PR→signup dropoff).
5. Prioritize Q focus: Optimize top 1-2 loops (e.g., expand GitHub to GitLab).

**Examples (Snyk):**
- GitHub PR loop: Auto-fix vulns, brand PRs → clicks → accounts.
- Programmatic SEO: Snyk Advisor indexes OSS packages + security score.
- Education: Free bite-size lessons → traffic → trials.

## 2. Build Cross-Functional Growth Teams
Structure by outcome (acquisition/activation/monetization + platform). Start acquisition/activation first.

**Team Composition (per outcome team, 6-8 people):**
- 2-3 Engineers (fast iteration, discard code easily).
- PM, Designer, Growth Marketer (SEO/content toolbox), Decision Scientist (predictive models).
- Align KPIs/objectives.

**Hiring/Alignment:**
- Fit: Curiosity, user-focus, embrace imperfection (growth engs).
- Education: Reforge/internal on loops/experiments; start simple (A/B before multi-variate).
- Vs. core product: Growth owns outcomes, not always code (use experiment reviews).

**Org Integration:** Embed in developer journeys; transparent comms (ad-hoc experiment plan reviews with stakeholders).

## 3. Define Activation Metric
Team-level habit indicating value (not login). Correlate with retention.

**Steps:**
1. Define retention (e.g., fixing vulns monthly).
2. Analyze data (ML/quantile): Find habit moment correlating with 3mo retention (e.g., team fixes vuln in 30 days).
3. Backfill: Setup → Aha → Habit steps (e.g., connect repo → find vuln → fix).
4. Track team aggregate (security = team sport).

**Snyk Example:** Team fixes ≥1 vuln in 30 days post-creation → 3x retention lift.

## 4. Design Freemium/Trials
Free: Growth loops/promoters (low cost). Paid: Governance/scale.

**Steps:**
1. Map drivers: Free→Paid (e.g., secure biz-critical code → reporting).
2. Free: Loops (PRs, scans); limit high-cost (e.g., Heroku free-tier kill).
3. Trials: Self-serve, time/usage-based; test cohorts (low-engagement → enhanced free).
4. Track product-driven revenue (pre-sales activity → NRR lift).
5. Iterate: Challenge assumptions quarterly.

**Snyk:** Free scans/PRs; paid governance. Self-serve scales large now.

## 5. Run Core Processes
### Vision/Mission Framework
- **Vision:** "In the future, [market nirvana, 5-10yrs, company-agnostic]."
  - Snyk Growth: "Every developer securely unleashes their creativity."
- **Mission:** "[Differentiated how] to realize vision."
  - Snyk: "Connect every developer/org to Snyk value via frictionless self-serve adoption/expansion."

Apply per team.

### Impact/Learnings Reviews
- **Weekly (team):** PM facilitates. Discuss documented learnings (data/experiments/research), implications, cross-team utility. Minimal metrics/what-did-we-do.
- **Monthly (group):** Directors share top learnings. Record/share company-wide.
- Template (Airtable/Notion):
  | Learning | Source | Implications | Next Steps | Cross-Team? |
  |----------|--------|--------------|------------|-------------|
  | PR→signup 20% | Experiment | Optimize CTA | A/B test | Sales (PLS signals) |

### Data/Experiments
- Early: Behavioral tracking (Segment→Amplitude), schema tests in CI.
- Tools: Amplitude (analytics), FullStory (replays), Sprig (surveys), Airtable (experiments/research), UserInterviews.
- Socialize: Slack channels, recordings.

## When to Use Bundled Resources
No large refs needed; use inline examples. For complex: Create `references/loop-templates.md` for diagrams.

**Apply:** For user query, select relevant section(s), run steps with their context/data, output plan/recommendations + next experiment hypothesis.
