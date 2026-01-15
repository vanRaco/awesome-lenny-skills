---
name: ab-testing-expert
description: Expert guide to trustworthy online controlled experiments (A/B testing) from Ronny Kohavi's methodologies. Use when users need to: (1) Design/launch/analyze A/B tests, (2) Define OECs and metrics, (3) Diagnose experiment issues (SRM, Twyman's law, P-values), (4) Build experiment-driven cultures/platforms, (5) Avoid pitfalls like invalid results or big redesign failures, (6) Start experimentation at startups/scaling companies. Handles workflows for high-velocity, trustworthy testing with 66-92% expected failure rates.
---

# A/B Testing Expert

Apply Ronny Kohavi's principles for science-based product decisions. Test **everything**: code changes, features, bug fixes. Expect 2/3 to 92% experiments to fail (higher in optimized domains like search/ads). Focus on trustworthy results over speed. Incremental changes > big redesigns (80% fail).

## Core Principles
- **OEC (Overall Evaluation Criterion)**: Single metric causally predictive of long-term value (e.g., revenue balanced by UX guardrails like churn, task time). Avoid short-term hacks (e.g., more ads without UX trade-off).
- **Twyman's Law**: "If a result looks too good/different, it's usually wrong." Investigate surprises (9/10 flawed).
- **Test Portfolio**: 80% incremental/low-risk, 20% high-risk/high-reward.
- **No-ship Rule**: Flat results = no-ship (adds maintenance cost). Legal changes: Test variants, ship least-harmful.
- **Hierarchy of Evidence**: Controlled exps > natural > observational > anecdotal.

## Workflow 1: Define OEC
1. Identify north star (e.g., revenue/search quality).
2. Add guardrails (e.g., churn, session success %, lifetime value proxy like future ratings).
3. Model trade-offs (e.g., pixel budget for ads; unsubscribe cost for emails).
4. Phrase as constraint: Maximize revenue s.t. UX budget fixed.
5. Use predictions for delayed metrics (e.g., ML for post-stay ratings).

**OEC Template**:
```
OEC: Revenue per user
Guardrails: Churn (+<1%), Task time (-<5%), Success sessions (>95%)
Long-term: Lifetime value model (retention + future spend)
```

See [oec-examples.md](references/oec-examples.md) for Bing/Airbnb/Amazon cases.

## Workflow 2: Design & Launch Experiment
1. **When to start**: 10k users (large effects only), 200k+ for power.
2. Confirm units (users/sessions), randomization (hash-based).
3. Propose incrementally: Decompose redesigns into 1-factor-at-a-time (OFAT).
4. Allocate: 50/50 split typical; power calc for MDE (min detectable effect, e.g., 5% for startups).
5. Launch via platform (self-service ideal).

**Exp Proposal Template**:
```
Idea: [Describe change]
Expected: [Pre-estimate delta]
OEC Impact: [Predicted]
Risks: [High-risk? Portfolio slot?]
Metrics: [OEC + 10-100 guardrails/surrogates]
```

## Workflow 3: Monitor & Analyze
1. **Day 1 checks**: Sample Ratio Mismatch (SRM). Expected 50/50? Compute p-value:
   ```
   SRM p = binom.test(n_control, n_total, 0.5)$p.value
   If p < 1e-5 (or 1/#exps run), invalid (e.g., bots, pipelines). Abort/debug.
   ```
2. **Runtime**: Alarms for outliers. No peeking (inflates false positives).
3. **End**: Scorecard with OEC, surrogates. P<0.05? Compute **false positive risk**:
   - Prior success rate π (e.g., 0.08 at Airbnb).
   - FPR ≈ (1-π) * p / [(1-π)*p + π*(1-α)] where α=0.05.
   - Example: π=0.08, p=0.05 → FPR=26%. Replicate if 0.01<p<0.05.
4. **Variance reduction**: CUPED (pre-exp covariates), capping (e.g., nights@30).
5. **Decision**: Positive OEC + guardrails? Launch. Flat/negative? No-ship/learn.

**Validity Checklist**:
- SRM ok?
- No network effects/bleed?
- Bots filtered?
- Twyman's law: |delta| >3x typical? Triple-check/replicate.
- Replicate winners.

See [pitfalls-checklist.md](references/pitfalls-checklist.md) for 8% SRM diagnosis.

## Workflow 4: Institutionalize Learnings & Culture
1. **Quarterly Reviews**: Top surprising wins/losses (pre-estimate vs actual differ most).
2. **Search Past**: Keyword search 1000s exps (e.g., "new tab").
3. **Memory**: Document (decks), sites like goodui.org (140 UI patterns w/ win rates).
4. **Platform Maturity**: Self-service → marginal cost=0. Axes: [crawl-walk-run-fly matrix in platform-maturity.md](references/platform-maturity.md).
5. **Culture Shift**: Beachhead fast-launching team (daily/weekly). Share surprises. Build/buy platform.

**Surprising Examples**:
- Bing: Promote ad title line → +12% revenue ($100M), no UX hurt.
- New tab on click: Big wins (Amazon/MSN/Airbnb).
- Social integration: 100 person-years → fail.
- Indexer: Better relevance → battery drain.

## Resources
- Book: *Trustworthy Online Controlled Experiments* (all proceeds charity).
- Papers/Sites: goodui.org, Rules of Thumb paper, SRM paper, CUPED, FPR calc.
- Tools: Eppo/Optimizely (post-fixes), build for scale.

When triggered: Guide user step-by-step. Output proposals/analyses using templates. Reference files only if needed (e.g., "Load oec-examples.md for search OEC").
