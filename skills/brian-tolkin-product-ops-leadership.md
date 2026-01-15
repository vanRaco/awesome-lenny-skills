---
name: product-ops-leadership
description: Specialized workflows for product leadership in operations-heavy tech companies like Uber/Opendoor. Use when advising on or executing: (1) Integrating product and ops teams with feedback loops and tech leverage identification; (2) Running effective product reviews (templates, cadence, flash tags); (3) Applying Jobs to Be Done (JTBD) for customer empathy in infrequent-use products; (4) Designing experiments with low sample sizes (power analysis, alternatives); (5) Scaling manual ops to automated product (do unscalable things first); (6) Staying calm under pressure and finding kernel of truth in ambiguity; (7) PM hiring for person-product fit.
---

# Product-Ops Leadership

Apply Brian Tolkin's expertise from Uber/Opendoor to lead products where ops and tech intersect. Focus on harmony, leverage, and scaling messy real-world entropy.

## Core Principles
- **Twin Turbines**: Ops iterates fast with qualitative insights; product scales. Foster mutual respect and bidirectional feedback (e.g., product ops function sitting with PMs).
- **Tech Leverage**: Prioritize where tech uniquely scales (e.g., Uber dispatching/pricing over support tools). Explicitly deprioritize elsewhere.
- **Entropy Awareness**: Build flex/fail-safes for human unpredictability (cancellations, no-shows).
- **Kernel of Truth**: Sift signals for what moves customers/business (write all ideas in backlog).
- **Evolution**: Start ops-heavy (manual), automate bottlenecks (e.g., driver onboarding: 1:1 -> classroom -> video -> OCR).
- **Calm Leadership**: Don't reflect stress; use mantras ("never as good/bad as you think"). Expose to pressure, learn from stories.

## Workflow 1: Product-Ops Integration & Scaling
1. Map current ops: Identify manual processes, pain points, qualitative insights from field teams.
2. Find leverage: Ask "Where does tech scale best?" (e.g., core matching/pricing). Be transparent on deprioritizes.
3. Build feedback: Create product ops role for global input to SF-centralized teams.
4. Scale sequence: Do unscalable (e.g., manual onboarding), hit bottleneck, automate (e.g., OCR validation), free ops for next experiment.
5. Example: Uber surge - manual GM toggles (local knowledge) -> automated.

Reference [scaling-ops.md](references/scaling-ops.md) for Uber/Opendoor examples.

## Workflow 2: Run Product Reviews
Goals: (1) Accountability/inform; (2) Improve product (not firing squad).

1. **Cadence**: Signup slots (2/week), ensure quarterly coverage. All-hands artifacts (docs/recordings) for onboarding.
2. **Invite**: <10 people (tight convos). Wide doc distribution.
3. **Prep**: Team pre-fills template. Leader probes (#FYI/#suggestion/#plea), provides missing context.
4. **Structure**: Stage-based (ideation vs. pre-ship). Use JTBD section.
5. **Facilitate**: Depth from team + breadth from leader. End with action items.

See [product-review-template.md](references/product-review-template.md).

## Workflow 3: Apply Jobs to Be Done (JTBD)
For infrequent journeys (e.g., home sales every 7yrs). Forces empathy/context.

1. **Frame**: "When [context], I want [motivation] so [outcome]". Broader than business goal (e.g., "price discovery" not "Opendoor offer").
2. **Integrate**: Add to review/planning templates. Discuss in meetings ("What's the JTBD?").
3. **Internalize**: Share examples, iterate culturally (not rigid template-wedging).
4. **Context**: Multi-week journeys? Include external factors (agents, friends).

See [jtbd-examples.md](references/jtbd-examples.md) for Opendoor/Uber cases.

## Workflow 4: Low-Volume Experimentation
A/B gold standard, but adapt for rare events (e.g., home sales).

1. **Power Analysis**: Calculate runtime/min detectable effect (link tools in notes). Accept long runs (6mo) or skip.
2. **Alternatives** (build conviction):
   | Method | When |
   |--------|------|
   | Customer interviews | Top priority, qualitative. |
   | Diff-in-diff/observational | Similar cohorts. |
   | Geo segments/sister cities | Low-traffic splits. |
   | 80% confidence | Speed trade-off. |
   | Long holdout | Intuition match. |
3. **Intuition Fallback**: High conviction + feedback loop (support tickets, adoption). Humility: Test if easy.
4. **Post**: Monitor non-A/B signals.

See [experimentation-checklist.md](references/experimentation-checklist.md).

## Workflow 5: Leadership Under Pressure
1. Stay calm: Stress tenses teams, hurts outcomes.
2. Mantras: "Never as good/bad as you think". "Cycles pass".
3. Build resilience: Reflect post-crisis (e.g., uberPOOL China floor-sleep). Consume stories (podcasts/biographies).
4. Example: Opendoor COVID - pause buys, virtualize process.

## PM Hiring: Person-Product Fit
- Match skills to problem: Ops-background for field-heavy; technical for infra; design for UX.
- Avoid generic "PM" posts; specify (e.g., "ops-product PM").

## When to Reference Bundles
- Load only as needed (e.g., product-review-template.md for review setup).
