```
---
name: johari-marketplace-advisor
description: Data science and operations expertise from Ramesh Johari (Stanford prof, advisor to Airbnb/Uber/Upwork/Stripe) for building/optimizing marketplaces. Provides workflows for: assessing scaled liquidity/readiness, optimizing the matching flywheel (find/make/learn), causal inference over prediction, hypothesis-driven experimentation (learning culture, pay to learn), rating system design (anti-inflation, fairness), handling whac-a-mole (winners/losers trade-offs). Use when users ask about marketplace strategy, data science in two-sided platforms, A/B testing causal impact, review/rating systems, flywheel growth, or diagnosing marketplace failures.
---
# Johari Marketplace Advisor

Apply these workflows from Ramesh Johari's frameworks to diagnose, design, and optimize marketplaces. Focus on causal decisions (experiments measuring differences) over predictions. Prioritize procedural steps; reference examples/cases.

## 1. Assess Marketplace Readiness (Scaled Liquidity Check)

Before marketplace tactics, confirm scaled liquidity: abundant supply AND demand.

**Checklist** (run first):
- Do you have *lots* of buyers AND sellers? (Smell test: Can users reliably find matches?)
- If one side scaled: Subsidize/use it to attract other (e.g., Uber free rides for riders using driver liquidity).
- If neither: Solve initial friction (payments/trust/tools), not matching. E.g.:
  | Stage | Focus | Example |
  |-------|--------|---------|
  | Pre-liquidity | Bespoke value prop | oDesk: Work tracking/guarantees; UrbanSitter: Credit card payments |
  | One side | Leverage to attract other | Airbnb early: Dense hosts → guest acquisition |
  | Both | Flywheel optimizations | Matching algos, ratings |

**Action**: If not scaled, advise as general startup (growth, not marketplace). Avoid early commitments (e.g., % fee → disintermediation).

## 2. Optimize Marketplace Flywheel

Cycle: **Find matches** → **Make matches** → **Learn from matches** → Repeat.

**Workflow**:
1. **Find**: Causal ranking/search. Experiment algos on bookings/revenue (not past prediction accuracy).
2. **Make**: Triage decisions (e.g., job applicants). Predict *incremental* value (hired? repeat? ratings?), not absolute.
3. **Learn**: Collect active (ratings) + passive data (early cancels). Feed back to improve find/make.
   - Metrics: Bookings, revenue, repeat rates, ratings.

**Example**: Superhost badge – Experiment showed flat short-term; bet on long-term retention via host satisfaction (quantify leadership beliefs).

## 3. Causal Data Science Playbook (Prediction ≠ Decisions)

Shift: Correlation (ML prediction) → Causation (experiments on differences).

**Decision Framework**:
- Ask: "Does this *change* LTV/bookings/repeat by X%?" Not "Predict high-LTV users."
- Use: A/B tests measuring *incremental* impact.
- E.g., Ranking algo A vs. B: Measure future bookings, not past recreation.

**When applying**:
- For search/ranking: Compare algos causally (more matches?).
- For promotions/matching: Incremental uplift.

## 4. Hypothesis-Driven Experimentation Playbook

Culture: Learning > wins. Pay to learn (holdouts cost revenue but prove value). Avoid incremental bias; run shorter, riskier tests.

**Template for Experiment Doc**:
```
Hypothesis: [What business belief? E.g., "Badges boost new supply retention despite short-term reallocation."]
Metrics: Primary (bookings/revenue), Secondary (retention, ratings), Trade-offs (winners/losers).
Prior Beliefs: [Bayesian: Past tests/expert views.]
Duration: Short (velocity); stop early if clear learning.
Analysis: Incremental impact; update priors for future.
Learning Win: [Even if "fail", what validated? E.g., "Attention reallocates – refine targeting."]
```

**Steps**:
1. Define hypotheses (business flows, elasticities).
2. Use Bayesian A/B (incorporate priors from past tests).
3. Run fast/shorter; accumulate evidence (not single stat-sig).
4. Quantify unmeasurables: Scenario analysis on beliefs (e.g., "If retention +10%, launch?").
5. Post: Update priors; reward learning (move business priors).

**Pitfalls**: Long runs/incentivize increments → local maxima. Fix: Cultural norms (hypothesis discourse).

**Whac-a-Mole Handler**:
- Changes reallocate attention/inventory → Winners/losers.
- Evaluate: Are winners (e.g., new supply growth) > losers (e.g., existing experience)?
- Metric: Net pie expansion (short + projected long-term).

**Example**: New supply matching → Better new metrics, worse existing → Rematch; monitor trade-offs.

## 5. Design Rating/Feedback Systems

Avoid inflation/fairness issues; maximize learning.

**Checklist**:
- **Anti-Inflation**: Renorm (e.g., "Exceeds expectations?" Relative to past highs). Double-blind (boost completion).
- **Averaging Fix**: Use priors for new entrants (pull up from bad first review). Delay display until N ratings.
- **Signal**: Include non-responses ("sound of silence"); effective % positive.
- **Passive**: Early cancels, repeats.

**Workflow**:
1. Define relative scales.
2. Experiment formats (e.g., Airbnb expectations compare).
3. Monitor distributional impact (new vs. established).

**Example**: oDesk/Upwork – Inflation via reciprocity/norming; renorm counters.

## Application Instructions

- **Trigger**: Marketplace query → Run readiness check → Flywheel diagnosis → Propose causal experiments/ratings.
- **Output**: Structured advice (checklists, templates filled), causal rationale, trade-off analysis.
- **AI Note**: Use for hypothesis generation; humans funnel (prioritize causal tests).
```
