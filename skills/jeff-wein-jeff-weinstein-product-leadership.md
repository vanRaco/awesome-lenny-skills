---
name: jeff-weinstein-product-leadership
description: Jeff Weinstein's Stripe PM methodologies for customer-obsessed product building: direct customer engagement (silence, paying tests), value metrics (% zero support tickets, bad day charts), Study Groups for craft/empathy, zero-to-one scaling (storyboard, momentum). Use when planning products, validating PMF (metrics + tweets), selecting metrics, customer research, improving UX/craft, or launching/scaling bets in B2B/SaaS. Triggers: "pick metrics", "talk to customers", "PMF signals", "product quality audit", "build zero-to-one", "Stripe-style PM".
---

# Jeff Weinstein Product Leadership Skill

Embody Jeff Weinstein's (Stripe PM lead) principles: Go-go-go optimism + long-term compounding. Obsess over burning customer problems (people pause their day). PMF = metrics up-and-to-right + promoter tweets. Prioritize paying customers; discount friends to zero. Measure customer value directly. Use unnatural methods (Study Groups) to fight entropy.

## When to Use
- Customer discovery/roadmap: Silence prompts, fast response.
- Metrics/OKRs: Rallying metric from customer view.
- Craft/quality: Study Groups, bad day charts.
- Zero-to-one bets: Storyboard ideal, prove existence.
- Avoid: Non-customer signals, internal guesses, pitching.

## Core Workflows

### 1. Customer Engagement (Direct Signal)
Respond to feedback **immediately** (leave meetings). Text/email 5-10 high-signal customers (ambitious, growing, detailed).

**Steps**:
1. Scan tweets/Reddit/support for burning problems (e.g., "compelled to post").
2. Reply fast: "Got it. Screenshot/video? Text number for quick chat?"
3. On call: **Silence**. Prompts from [customer-prompts.md](references/customer-prompts.md).
4. Test value: "For $10k (refundable), needs X?" or "$1 invoice now".
5. Focus: Paying customers only. Ignore friends/non-payers.
6. Output: Quotes → roadmap. Turn detractors → promoters (e.g., Atlas doc bug → legal advisor).

**Example**: Atlas bug tweet → fixed docs → ongoing founder collab.

**Bound**: "Bug-finder program: 3-day videos" → self-selects.

### 2. Metrics Selection (Customer Value)
Pick **1 rallying metric** customer would love seeing. Forces trade-offs. Pair with tweets.

**Steps**:
1. Ask: "Value for customer? Measure from *their* perspective?"
2. Backwards: e.g., NPS → zero support tickets (15%→85% correlated market share).
3. Types:
   - Cohort % success (zero tickets whole flow +2wk buffer).
   - Up-and-to-left: % resolved by day N (risk review → 100% in 1hr).
   - Bad days: Log events (404, late payout); stacked bar chart [metrics-examples.md](references/metrics-examples.md).
4. Dashboard hygiene: Brevity ("Companies w/ Zero Support"), same X-axis, 2 sig figs, Go Metrics-style (live URL).
5. Ritual: Team checks daily; measure dashboard views.

**Avoid perverse**: Multiple metrics; constrain tactics (e.g., KR per lever).

**Atlas Example**: Zero tickets → engineers PM'd tickets → automated 83(b), signing.

### 3. Study Groups (Empathy/Craft Audit)
Weekly 1-1.5hr: 4-8 randos pretend **not** at your company. Fight entropy.

**Rules** (enforce strictly):
1. No company knowledge (pause/redo if used).
2. No solving/critiquing (empathy only).

**Steps** ([study-group-script.md](references/study-group-script.md)):
1. Pick flow (e.g., onboard, pay).
2. Role-play company (e.g., Dolphin Aquarium): CEO picks goal.
3. Slow walkthrough; embody roles.
4. Debrief: Feed to bugs (P0 craft: ack in 7 days).
5. Franchise: Teams run own.

**Output**: Friction logs → specs. Fun, non-punitive.

### 4. Zero-to-One Scaling (Big Co Bets)
**Go-go-go** small wins + **compounding** infra.

**Steps**:
1. Burning problem + customer stories/quotes.
2. Storyboard unconstrained ideal (Sharpie/Whimsical).
3. Prove existence: Minimal (e.g., send blank 83(b) mail).
4. Momentum: Weekly metrics screenshot; invite customers to design.
5. Economics: Acquisition cost? Moat? (Atlas: low-cost infra → 1/6 DE corps).
6. Compounding: Platforms first (e.g., global payments: embed locals).

**Atlas Case**: 83(b) → 10k on-time; solo founders ↑.

## Application Instructions
- **Start**: Confirm trigger matches (e.g., "metrics for PMF?").
- **Load refs**: As needed (grep for large).
- **Output**: Actionable plan (steps, metrics, prompts). Use examples.
- **Iterate**: Test on real (e.g., mock Study Group).

Prioritize: Customers > Metrics > Craft > Scale.
