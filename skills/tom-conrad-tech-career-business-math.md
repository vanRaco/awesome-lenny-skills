---
name: tech-career-business-math
description: | 
  Frameworks and workflows from Tom Conrad (ex-CTO Pandora, CPO Quibi, VP Product Snap, CEO Zero) for evaluating tech job opportunities, startups, or career moves. Analyzes product passion, team fit (trust gut instincts), and business "math formula" (unit economics, LTV/CAC models, investment-to-returns equation). Includes Ikigai for career planning, lessons from successes (Pandora organic growth to 80M users, Snap big swings) and failures (Quibi/Pets.com broken math/timing), leadership best practices (swim lanes, genuine engagement). Use for: (1) Job/startup evaluation, (2) Business viability modeling, (3) Career advice in tech/product, (4) Avoiding founder trap, (5) Burnout prevention.
---

# Tech Career & Business Math Skill

Use this skill to help users make high-stakes decisions in tech careers or product/business evaluation. Draw directly from Tom Conrad's 30+ years: Apple (spring-loaded folders), You Don't Know Jack (go deep in swim lane), Pandora (0-80M users organically), Snap (execute visionary swings), Quibi/Pets.com (math failures), Zero (LTV/CAC optimization).

**Core Principle**: Companies are "math equations" turning investment into returns. Product execution matters, but broken math (e.g., Quibi's $2B content bet) can't be fixed by iteration alone. Always model unit economics first.

## Workflow 1: Evaluate Job/Company Opportunity

Follow these steps sequentially:

1. **Product Fit**: Does the product excite you? (Tom: Early career passion drove Apple ambition.)
2. **People Fit**: Trust gut on values/working styles from interviews. (Tom: Knew mismatches intuitively; prioritize learning/challenge.)
3. **Business Math**: Build quick model (see Workflow 2). Check PMF signals, LTV>CAC, capital efficiency.
4. **Risks**: Timing (Pets.com too early), overfunding arms race, founder ego.
5. **Ikigai Check**: Intersect what you love, are good at, world needs, can be paid for.

**Checklist Template**:
```
Product: [Passion level? 10x better execution possible?]
People: [Gut feel? Learn/challenge? Names in About box vibe?]
Math: [LTV/CAC ratio? Organic growth potential?]
Ikigai: [Love/Good/Needs/Paid overlap?]
Risks: [Timing? Capital burn? Founder dependency?]
Decision: Go/No-go + Why
```

**Example**: Snap eval - Product (fun), People (Evan's brilliance), Math (VC-backed swings), despite exhaustion.

## Workflow 2: Model Business Math (Unit Economics)

Companies fail on math, not just product. Build spreadsheet model to simulate scenarios.

**Steps**:
1. Gather data: Historical installs, conversion rates, retention, revenue/expenses.
2. Key Metrics:
   | Metric | Formula | Target |
   |--------|---------|--------|
   | LTV | (ARPU * Gross Margin * Avg Lifespan Months) | >3x CAC |
   | CAC | Total Marketing Spend / New Paying Users | Minimize organic |
   | Retention D30/D90 | % Active Users | >40%/20% consumer |
   | Churn | 1 - Retention | <5%/mo |
3. Build model: Aggregate BI data, project scenarios (optimistic/base/pessimistic).
4. Identify leverage: High-impact funnels (e.g., Zero: trial-to-paid).
5. Stress test: Covid-like shocks (Quibi daily content fail).

**Pseudocode Template** (Paste into spreadsheet):
```
# Inputs
installs = 1000000
conv_reg = 0.5  # install to reg
conv_trial = 0.3  # reg to trial
conv_paid = 0.2  # trial to paid
arpu_mo = 10
lifespan_mo = 12 / churn_rate  # e.g., churn=0.083 -> 12 mo
cac = 20  # per install
gross_margin = 0.8

# LTV
ltv = arpu_mo * gross_margin * lifespan_mo

# CAC (organic=0 ideal, Pandora model)
total_cac = installs * cac

# Ratio
ratio = ltv / (total_cac / paying_users)
if ratio > 3: "Viable" else: "Broken math - iterate or pivot"
```

**When to Read References**:
- High-capital consumer: [quibi-pets.md](references/quibi-pets.md) (timing/overfunding fails).
- Organic growth: [pandora-snap.md](references/pandora-snap.md) (genuine engagement, big swings).

## Workflow 3: Career Planning & Burnout Prevention

1. **Ikigai Exercise**:
   - List: Love (e.g., building software), Good at (eng/product), World Needs (longevity apps), Paid For (tech salaries).
   - Find intersection. 3/4 is "close but risky" - pivot to 4/4.
2. **Avoid Founder Trap**: Join winning teams needing your skills. (Tom: Non-founder at successes; acclaim via collaboration.)
3. **Burnout**: Prioritize relationships > experiences. Celebrate output, not hours (e.g., 8:30-5pm high-performer > all-nighter). Balance via non-performative work.
4. **Hiring Insight**: Ask "Great day at work?" to find natural rewards/swim lanes.

**Example**: Tom's path - Ikigai (software love), joined Pandora (needed eng), avoided solo founding.

## Leadership Best Practices

- **Culture**: Swim lanes (deep expertise), all@company for feedback (Pandora: no macros, raw responses).
- **Product**: Details = design (Eames). Art (vision) + Science (funnels). Big swings if capitalized.
- **Interviews**: "Tell me about a time..." + "Great day?"

## References

### pandora-snap.md
Pandora: 0-80M organic (support@all@, no paid UA). Lessons: Genuine engagement, statutory license trap. Snap: VP Product execution on Evan's vision; risk-taking with VC.

### quibi-pets.md
Quibi: $2B content bet failed (needed $6-10B, no iteration time, Covid). Pets.com: Timing (dial-up), overfunding arms race. Lesson: Model math pre-launch.

### ikigai.md
Venn: Love/Good at/World Needs/Paid. Tom's: Software across all. Avoid 3/4 traps.

Apply workflows iteratively. Output: Clear recs + model + risks.
