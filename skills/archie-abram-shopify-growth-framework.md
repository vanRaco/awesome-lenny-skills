---
name: shopify-growth-framework
description: Shopify-inspired framework for long-term growth in power-law businesses (e.g., ecommerce/SaaS platforms where winners drive cohort value). Captures strategies from Archie Abrams (Shopify VP Product/Head of Growth): optimize cohort GMV over churn/retention, absolute volumes over rates, long-term holdout experiments (1-3+ years with auto-reviews), monetary friction reduction, personalized onboarding, growth team structures (R&D + Marketing), KPI-free core product via taste/intuition. Use when advising on: (1) Growth strategy/roadmaps for scalable platforms, (2) Metric design to avoid gaming/incentives traps, (3) Experiment design/review with long horizons, (4) Funnel/cohort analysis, (5) Team organization for growth/product tension, (6) Onboarding/monetization levers like trials/incentives.
---

# Shopify Growth Framework

Apply this framework to build sustainable growth in power-law businesses: lower entry barriers, accept churn, let high-GMV winners subsidize cohorts. Focus on total cohort value (GMV/gross profit over 1-5 years) vs. short-term proxies. Use intuition ("aim heavy") for core product; metrics + long holdouts for growth.

## Core Principles
See [PRINCIPLES.md](references/PRINCIPLES.md) for full Shopify tenets (100-year vision, no wizards, architecture > features, make best product then monetize).

## Workflow 1: Select Anti-Gaming Metrics
Rates (conversion/retention) incentivize constricting prior funnel steps. Use absolutes.

1. Map funnel stages (e.g., signup → activated → first sale → GMV).
2. For each stage, track **absolute volume** (e.g., total activated users) + downstream impact (e.g., cohort GMV at 1/2/3 years).
3. Set goals on cohort totals: "Q1 cohort produces X GMV by year 3" vs. "Improve activation rate 2%".
4. Guardrail with efficiency (payback, LTV/CAC).
5. Monitor incentives: If volume drops upstream, investigate constriction.

**Example**: Growth products goal = incremental cohort GP lift (long-term experiment measurement).

## Workflow 2: Design & Review Long-Term Experiments
Short-term lifts often fade (30-40% neutral at 1 year); neutrals can turn positive. Ship positives/neutrals if intuition aligns.

1. **Design**:
   - Target new-user cohorts (50/50 split) or 5% quarterly holdout.
   - Instrument GMV/gross profit curves (not retention).
   - Ship winner to 100%; track original cohorts long-term.

2. **Review** (auto-ping at 3/6/9/12+ months):
   - Compare cohort GMV curves vs. control.
   - Categorize: Pull-forward (fades), neutral→positive (unlock pockets), flips.
   - Update leading indicators; learn (e.g., dunning lifts short-term payments but no GMV).

3. **Decision**:
   | Short-term | Long-term | Action |
   |------------|-----------|--------|
   | Positive | Positive | Scale |
   | Positive | Neutral | Learn; don't overcredit |
   | Neutral | Positive | Ship (intuition win) |
   | Negative | N/A | Kill |

See [EXPERIMENTS.md](references/EXPERIMENTS.md) for cases (payment dunning, store sections).

## Workflow 3: Optimize Key Levers
Prioritize up-funnel volume.

1. **Monetary Friction**: Test trials, incentives, price points. Expect lower quality signal but unlocks bootstrappers.
2. **Onboarding**: Collect extra signup info → personalize guidance (e.g., in-person vs. online). Pre-configure elements in-product (no wizards).
3. **Funnels**: Hybrid self-serve/sales; measure incrementality (holdouts per channel/outcome).
4. **Analysis**: Plot cohort GMV curves; forecast organic baseline + lift needed.

## Workflow 4: Structure Growth Organization
~600-person growth org: R&D (fast/metric-driven) + Marketing.

- **Growth R&D**:
  | Pillar | Focus |
  |--------|-------|
  | Growth Products | Landing → onboarding → monetization → engagement feed |
  | Enable | Experiment/BI/comms tools for all Shopify |
  | Support Tooling | AI/help center for merchant success |

- **Growth Marketing**: Paid, affiliates, email, SEO, content (LTV/CAC guardrails).
- **Core Product Integration**: Growth proposes; core reviews for taste/architecture (6-week R&D reviews, okay-to by leads/Tobi). Resolve via trust/experiments.

For smaller teams: Embed growth PM/eng/design near product; centralize enablement.

## Application Guide
- **User Query**: "Optimize my SaaS funnel" → Run Workflow 1-3; propose experiments.
- **When Core vs. Growth**: Core = 100-year taste (no KPIs); Growth = cohort value (metrics + holdouts).
- **Scale Check**: For power-law (e.g., marketplaces), prioritize volume; for subscription-only, blend with retention.

Load [METRICS.md](references/METRICS.md) for absolute vs. rate deep-dive; [ORG.md](references/ORG.md) for full team details.

---
