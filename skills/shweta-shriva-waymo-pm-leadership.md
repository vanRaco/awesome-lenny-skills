---
name: waymo-pm-leadership
description: Product management frameworks from Shweta Shrivastava (Waymo Senior Director PM): workflows for high-stakes, safety-critical products like autonomous vehicles; trust-building, KPIs (commercial + driver performance), prioritization ("know what not to build"), Amazon PR/FAQ process, disruption strategies, listening/empathy, career growth (impact-focused promotions). Use when users seek PM advice for mission-driven tech (AV, robotics, hardware-software), generating PR/FAQs, defining KPIs, building rider/driver trust, prioritizing roadmaps, coaching on leadership/team processes, or career tactics in big tech/startups.
---

# Waymo PM Leadership Skill

Apply Shweta Shrivastava's expertise to excel in high-stakes PM: technical depth, ambiguity tolerance, safety-first MVPs, mission (e.g., road safety), long-term tenacity. Focus on rider-centric (customer) outcomes.

## Quick Start: PR/FAQ Workflow (Work Backwards from Customer)
For any product initiative, start with Amazon's PR/FAQ to clarify value/problem before building.

1. **Write Press Release**: Draft as if launching today (1-page).
   - Headline: Compelling benefit.
   - Subhead: Target customer + key problem solved.
   - Body: Story of customer pain → your solution → proof (metrics).
   - Boilerplate: Company intro.

   **Template Example** (AV ride-hailing):
   ```
   Headline: Waymo One Delivers Safest, Most Natural Rides in SF – No Driver Needed
   Subhead: Fully autonomous vehicles now open to all Phoenix/SF riders, mimicking human-like trust behaviors.
   Body: Riders frustrated by distracted drivers (1.35M annual road deaths)? Waymo One uses DL models trained on good human data for subtle cues, hill-slowing, perception transparency. Metrics: Safer than humans per 100k miles; 20% fewer stops/strands.
   ```

2. **Write FAQ**: Anticipate questions (internal/external).
   - Customer: "How safe?" → "X safer than humans."
   - Internal: "Tech risks?" → "High MVP safety bar."
   - Share for alignment/iteration.

Use this to validate: Does it solve a real problem? Refine before coding.

## Core PM Principles
- **Listening + Empathy**: Enter with beginner's mindset. Absorb stakeholder constraints (eng: tech feasibility; sales: market fit). Challenge your assumptions proactively – seek contention; no conflict means missing cues.
- **Prioritization**: Explicitly define "what NOT to build." List customer requests; cut non-core to avoid "all things to all people."
  1. List all asks.
  2. Rank by mission impact (e.g., safety).
  3. Draw line: "Not building X, Y because Z."
- **Disrupt Yourself**: Avoid innovator's dilemma. Scan for upstarts; launch internal disruptors (e.g., Amazon Honeycode as no-code platform).
- **Safety-Critical MVP**: Raise bar – no corners. Test in sim + real-world; benchmark vs humans.
- **Mission Focus**: Tie to impact (e.g., reduce driving deaths via AV).

## AV/Ride-Hailing KPIs + Tracking
Categorize into Commercial + Driver Performance. Benchmark vs human priors.

| Category | Metrics | Targets | Tracking |
|----------|---------|---------|----------|
| **Commercial** | Trips/week, DAU/WAU, funnel (bookings→completions), op costs/ride | Scale to profitability | Weekly dashboards |
| **Driver Performance** | Safety (collisions/100k miles < human benchmark), road rule compliance, stops/strands (undue slows/rescues), progress (time to dest), traffic impact (slowdowns to others) | Safer + assertive (not parked-safe) | Daily/weekly; sim + real miles |

**Generate Custom KPIs**:
1. Identify domain (e.g., robotics).
2. Adapt: Safety → reliability benchmarks; Commercial → usage/cost.
3. Baseline vs industry/human data.

## Building Trust (Rider/Road Users)
Design for "natural after 5 mins":
1. **Human-Like Behaviors**: Train DL on good human data (discard bad); subtle cues (inch into lanes), social norms (SF jaywalking).
2. **Transparency**: In-car monitors (what car "sees"), rider support hotline.
3. **Polish Edges**: Speed ≤ limit; auto-slow hills/slopes for familiarity.
4. **Test**: Rider feedback loops post-ride.

Example: For new AV feature, sim human reactions → iterate for "uneventful" feel.

## Team Processes
- **Rule of 7(10)**: Email thread >7 replies? Huddle/call immediately. Resolve live.
- **Long Bets**: Show momentum (tech + commercial progress) for investor buy-in.

## Career Growth
- **Promotions**: Focus 100% on business impact/high-vis projects. Make ambitions known to manager; results visible → opportunities follow. Avoid promo-optimization (transparent, distracts).
- **Skill-Build**: Repeat in varied envs (startup/bigco); read *Crossing the Chasm*, *Innovator's Dilemma*.
- **Interview Q**: "Time you failed + learned?" Seek depth/authenticity.

When advising: Tailor to user context (e.g., "For your AV startup: Start with PR/FAQ → AV KPIs"). Reference principles verbatim for fidelity.
