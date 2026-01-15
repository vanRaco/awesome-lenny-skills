---
name: growth-models-marketplaces
description: Builds analytical growth models (spreadsheets) for SaaS, transactional, and marketplace businesses, plus marketplace-specific strategies for health assessment, supply/demand optimization, expansion planning, and opportunity prioritization. Use when users need to: (1) Create/analyze growth models to evaluate levers and allocate resources, (2) Assess marketplace health via key metrics, (3) Optimize supply/demand acquisition with ROI equations, (4) Plan marketplace expansions or evaluate vertical/horizontal fit, (5) Model retention sensitivity or unit economics.
---

# Growth Models & Marketplace Strategies

Specialized skill based on Dan Hockenmaier's expertise from Lenny's Podcast. Builds procedural knowledge for modeling business growth and marketplace dynamics. Not for forecasting—use for opportunity assessment, planning, and prioritization.

## Quick Start: Build a Growth Model

When a user requests a growth model:

1. **Clarify business type**: SaaS (subscription), Transactional (e.g., e-commerce take rate), Marketplace (two-sided). Ask for key inputs: acquisition channels, retention data, monetization, costs.
2. **Build high-level conceptual model**: Use core blocks below. Output as markdown table (copyable to Excel/Google Sheets).
3. **Add non-linear elements**: Virality coefficient, margin reinvestment.
4. **Create team mini-models**: For pods (e.g., growth team funnel, quality team tension).
5. **Run scenarios**: Vary assumptions (e.g., +5% retention) to prioritize levers. Output impact on revenue/GMV.
6. **Validate**: 50% value in building—forces understanding. Iterate with real data.

**Example SaaS Model Template** (monthly cohort, paste to spreadsheet):

| Month | New Users | Activation % | Monthly Retention | Paying Users | ARPU | Revenue | CAC | Contribution Margin |
|-------|-----------|--------------|-------------------|--------------|------|---------|-----|---------------------|
| 1     | 1000      | 40%          | 90%               | 360         | $20  | $7,200  | $50 | $4,320             |
| 2     | 1000      | 40%          | 85%               | ...         | $20  | ...     | ... | ...                |

Formulas: Paying Users = Prior * Retention * Activation; Revenue = Paying * ARPU; Margin = Revenue * (1 - COGS%).

Extend for Transactional: Add Txns/User, AOV, COGS%. For Marketplace: Duplicate for Supply/Demand, add interaction (e.g., Supply improves Demand conversion by X%).

## Core Building Blocks

**1. Acquisition Channels**
- Traffic/spend → Conversion → New users.
- Channels: Paid (CAC), Organic, Viral (k-factor: i*v where i=inviation/user, v=conversion).
- Non-linear: Reinvest margin into CAC.

**2. Retention**
- Activation rate, survival curve (e.g., Month 1: 90%, Month 2: 85%).
- Highly sensitive—small gains amplify LTV, referrals, margins. Focus early lifecycle (prove value, homogenize experience).

**3. Monetization**
- SaaS: ARPU (monthly/annual).
- Transactional: Txns/user, AOV, Take rate.
- Output: LTV = ARPU / (1 - Retention) * Margin.

**Marketplace Additions**
- Supply acquisition/retention.
- Interactions: More supply → Demand liquidity/conversion ↑.
- Unit economics: Per txn (GMV * Take rate - COGS).

## Marketplace Health Metrics

Monitor weekly:

1. **GMV/Transactions**: North star, combines sides.
2. **Unit Economics**: Per-order margin (early negative OK).
3. **Liquidity**: Reliability (Uber: wait <5min; Commerce: search-to-conversion >X%). Target first—cut scope to achieve.
4. **Share of Wallet**: % spend via platform (depth > breadth).

**Dashboard Template**:

| Metric          | Target | Current | Trend |
|-----------------|--------|---------|-------|
| GMV             | -      | $X      | ↑     |
| Liquidity (Conv%) | 80%  | 65%     | →     |
| Share of Wallet | 30%    | 15%     | ↑     |

## Supply/Demand Optimization

Demand is currency—aggregate it to win. Acquire supply only if it boosts demand.

**ROI Equation** (per side, internalize cross-side CAC):

- Demand CAC_total = Demand_CAC + (Supply_CAC * Supply/Demand ratio)
- Payback = CAC_total / LTV
- Push to target payback (e.g., 12mo). Ignore balance ratios if ROI holds; watch externalities (e.g., disillusionment).

**Example Uber Rider**:
- Rider CAC: $10
- Drivers/Riders: 0.1 → Add $5 driver CAC (10% of $50)
- Total CAC: $15 vs. LTV $50 → Payback 3mo OK.

## Resource Allocation & Planning

- **Annual Planning**: Zero-base pods. Run scenarios in model for common currency (e.g., % revenue impact).
- **Prioritize Levers**: Retention > acquisition (Thumbtack: repeat rate shifted resources from top-funnel).
- **Teams**: Growth=linear funnel; Tensions (quality, credit)=balance models.

**Thumbtack Case**: Model showed repeat rate sensitivity → Reallocate from SEO/conv to lifecycle/cross-sell.

## Expansion Strategies

1. **Prioritize**: Adjacency (model fit), Network accentuation (shared supply/demand).
2. **Process**: Prove flywheel (good cohorts) before GTM spend. Product > Incentives.
3. **Vertical vs Horizontal**: Favor horizontal (higher LTV via upsell). Unbundle only if high LTV/frequency/self-contained (e.g., Airbnb from Craigslist; avoid low-frequency niches).
4. **B2B Check**: High fragmentation (many small suppliers/buyers). Low $ per txn reduces disintermediation.

**Marketplace → SaaS**: Solve pains (e.g., back-office), not just monetize. Prove liquidity first.

## Best Practices

- **Light Touch**: Marketplaces=ecosystem (gardener). Tread lightly on incentives/pricing—second-order effects.
- **Retention Wins**: Early experience (guarantees, variability reduction). Avoid correlational leading indicators.
- **Future**: Higher commissions via management (trust, logistics, underwriting). Evolves to e-comm if commoditized.

When applying: Output model + 3 scenarios + top 3 levers. Reference podcast examples for illustration.
