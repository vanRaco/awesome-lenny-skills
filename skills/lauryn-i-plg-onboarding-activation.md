---
name: plg-onboarding-activation
description: Workflows for optimizing PLG onboarding/activation (e.g., guided wizards, personalization), defining precise activation metrics (5-15% rate, retention-correlated), applying PLG funnel (Join-Evaluate-Upgrade-Expand), restraining experiments, reverse trials, growth team structure, and guardrails from Lauryn Isford's Airtable growth expertise (20% activation lift). Use when improving self-serve/PLG retention via onboarding; auditing flows; selecting metrics; mapping strategies/teams; PLG pricing/team advice.
---

# PLG Onboarding & Activation Optimization

Apply these workflows from Lauryn Isford's Airtable experience (e.g., guided wizard + Mole + personalization drove 20% activation lift). Focus on customer reality over assumptions. Prioritize rigor: customer interviews, behavioral analysis, metric breakdowns.

## 1. Define Activation Metric
Target 5-15% rate for high long-term retention correlation (low % = harder bar, bigger impact).

**Workflow:**
1. Plot retention curves; identify inflection (e.g., week 4 where retention stabilizes).
2. Test candidates: Must require substance (build + persist + collaborate). E.g., Airtable: Week 4 multi-user active/contributing.
3. Break into components/funnel: Signup type (team vs solo) → Survival to week N → Invites → Multi-user activity → Contribution depth.
4. Validate correlation: Cohort those hitting metric; check month 12/18/24 retention.
5. Add supports: Individual retention (e.g., week 2/4), sophistication ("Build" score: intermediate features used).
6. Set north star (output metric) + guardrails (e.g., no revenue drop).

**Template (adapt):**
```
North Star: Week [N] [multi-user/team] [active/contributing]
Supports:
- Retention: Week [2/4] retained
- Sophistication: [X] intermediate actions (e.g., automations, views)
Guardrails: [Revenue/conversion -10% max, join rate stable]
```

See [references/airtable-metrics.md](references/airtable-metrics.md) for Airtable breakdown (components, 20% lift drivers).

## 2. Audit/Redesign Onboarding Flow
Replace tooltips/naming features with outcome-focused guidance. For complex products: Reduce cognitive load via immersion.

**Audit Checklist:**
- Does it meet users where they are (basic needs first; advanced later)?
- Personalization: By learning/building style (visual vs data-forward, technical vs novice) > job role.
- Avoid traps: Feature naming ("This is automations"); premium push early; company assumptions.
- Metrics: Pre/post activation lift; qualitative (interviews: "Did you build value?").

**Redesign Workflow:**
1. Segment users: Interviews/surveys for personas (e.g., database-familiar vs explorers; builders vs collaborators).
2. Build guided wizard: Left: Questions/easy buttons (project type → fields). Right: Live visual preview.
3. Add ongoing education: Pop-up "Mole" for contextual tips (e.g., "Automate this step? One-click setup").
4. Personalize: Ask 1-2 questions post-signup; route experiences (e.g., teammate vs builder).
5. Test: Mocks → customer reactions → ship (minimal A/B unless high risk).
6. Iterate: Portfolio (wizard 1st, then Mole, personalization).

**Examples:** Airtable wizard (90% coverage, one-size-first then personalize); retired tooltips.

See [references/onboarding-patterns.md](references/onboarding-patterns.md) for wizard/Mole details, pitfalls.

## 3. Apply PLG Funnel
Framework: **Join** (acquisition) → **Evaluate** (onboard/activate/value proof) → **Upgrade** (premium conversion) → **Expand** (adoption/NDR).

**Workflow:**
1. Map current strategies: E.g., landing pages → Join; onboarding → Evaluate.
2. Identify gaps: Low evaluate? Onboarding. Stalled expand? Team invites.
3. Align teams: Acquisition (Join), Activation (Evaluate), Monetization (Upgrade/churn), Expand (emerging for large accounts).
4. KPIs per stage: Join (signups), Evaluate (activation), Upgrade (conversion), Expand (seats/NDR).
5. Revisit quarterly: Change north star if outgrown (e.g., revenue → user growth).

**Team Structure Template:**
```
- Acquisition: Join (top-funnel)
- Activation: Evaluate (onboarding)
- Monetization: Upgrade (pricing/churn)
- Expand: Adoption (large accounts)
```

See [references/plg-funnel.md](references/plg-funnel.md) for Airtable mapping, dynamic shifts.

## 4. Additional Workflows
**Experiment Restraint:** Ship non-dramatic changes post-rigor (interviews/mocks). A/B only for risk/big shifts. Culture: Reward customer impact > precise lifts.

**Pricing (Reverse Trial):** Freemium (user grab) + trial (show premium). Philosophy: Long-term user growth > immediate revenue.

**B2B Adapt:** More customer face-time (betas/prototypes); lower volume, higher care.

**Metrics Guardrails:** Monitor revenue/churn alongside north star. Change dynamically (6+ months stability first).

When using: Start with user goal (e.g., "Optimize onboarding" → Audit → Redesign). Load references as needed (e.g., for examples). Output: Actionable plan + metrics template.
