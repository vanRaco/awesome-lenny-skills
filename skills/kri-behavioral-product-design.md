---
name: behavioral-product-design
description: Apply behavioral science to optimize product experiences using the 3Bs framework (Behavior, Barriers, Benefits) from Irrational Labs. Use for diagnosing why features fail, designing interventions to boost engagement/conversion/retention (e.g., onboarding, signup, adoption), reducing undesired actions (e.g., misinformation shares), or analyzing flows. Triggers: "improve user activation", "increase bookings/signup", "why no engagement?", "behavioral tweaks for [flow]", "A/B ideas using psychology". Includes behavioral diagnosis workflow, key psychologies, tested patterns from Google/TikTok/One Medical.
---

# Behavioral Product Design

Transform product challenges into behavior change using psychology insights. Focus on predictable human biases to drive specific actions. Default to the 3Bs framework for analysis and interventions.

## Quick Start: 3Bs Workflow

For any product problem (e.g., low conversion, feature abandonment):

1. **Define Behavior**: Pick one uncomfortably specific target action correlating with retention/value. Argue until team aligns.  
   *Example*: Not "workout", but "Within 7 days of signup, complete two 10-min Peloton workouts with different instructors."

2. **Diagnose Barriers**: Map full path to behavior (see Behavioral Diagnosis below). Identify logistical (steps/friction) and cognitive (biases) blocks.

3. **Amplify Benefits**: Surface immediate rewards (today's dopamine, not future gains). Use "right for wrong" if needed.

4. **Design & Test Interventions**: Prioritize: Reduce barriers > Add immediate benefits. Run lit review + quant tests (see Testing).

Output a 3Bs table for clarity:

| 3B | Details | Interventions |
|----|---------|---------------|
| **Behavior** | [Specific action] | N/A |
| **Barriers** | Logistical: [list]<br>Cognitive: [biases] | [Reductions] |
| **Benefits** | Immediate: [e.g., completion checkbox] | [Amplifiers] |

## Behavioral Diagnosis

Map reality vs. what users say. Reveals overkill features (e.g., budgeting failed despite demand).

**Steps**:
1. Outline 50-300 steps from awareness to behavior (pre-product too). Use screenshots for flows.
2. For each step, tag psychologies/biases blocking progress.
3. Highlight friction humps (e.g., provider choice in One Medical).
4. Validate: Test if users actually do steps (analytics, not surveys).

*Example Output (One Medical onboarding)*:
- Step 10: Pick provider → Barrier: Choice overload → Psych: Uncertainty aversion.
- Intervention: Quiz → Recommend 1 provider + tomorrow's virtual slot → +20% bookings.

Do this first: Teams get lightbulb moments.

## Key Psychologies (Top from Transcript)

Use these to tag diagnosis and ideate:

| Psychology | Description | Product Fix Example |
|------------|-------------|---------------------|
| **Status Quo Bias** | Stick to yesterday's easy path. | Defaults/rules of thumb (e.g., "No Lyft weekdays"). |
| **Present Bias** | Prioritize now over future. | Immediate rewards (checkboxes, confetti). |
| **Uncertainty Aversion** | Avoid unknowns → paralysis. | Recommendations, previews (e.g., Lyft ETA). |
| **Information Aversion** | Dodge bad news/data. | Progressive reveal (e.g., hide test results initially). |
| **Completion Bias** | Crave finishing. | Progress bars, "error to fix" framing. |
| **Social Norms** | Follow the herd. | "Everyone syncs banks" (Study FinTech). |

Full "Sweet 16" via Irrational Labs resources; start here.

## Intervention Patterns

**To Increase Behavior** (e.g., signup, adoption):
- Reduce logistical: Defaults, auto-resume dropoffs (Wealthfront), limit choices.
- Reduce cognitive: Rules of thumb, recommendations post-quiz (One Medical +20%).
- Boost benefits: Engaging questions (dropdowns only; prime benefits, e.g., Apartment List → think supply; TytoCare quiz +43% purchase). Avoid open-text.
- Right for Wrong: Error messages motivate completion; deadlines as "gift" (Kiva conversion up).

**To Decrease Behavior** (e.g., misinfo shares):
- Add friction: Slow hot states (TikTok: Label + "Are you sure?" → -24% shares).
- Reconsider: Popups questioning self.

**Onboarding/Signup**:
- Ask benefit-engaging questions (e.g., "Pay bills daily/weekly?").
- Replace carousels with active engagement.

**Skepticism Rules**:
- Features demanding multi-steps fail (budgeting: 0% impact on spend).
- Test user work: Prove worth.

## Testing Workflow

1. **Lit Review**: Google Scholar/meta-analyses (keywords: "onboarding [domain]").
2. **Hypothesis**: 30+ variants from psych insights.
3. **Quant Pre-Test**: Prolific/MTurk; 1k users; multiple conditions vs. control (measure behavior, not "like").
4. **In-Product A/B**: De-risk with winners.

*TikTok Example*: Lit → accuracy reminders + hot/cold states → 5 popups tested → Label + "Are you sure?" launched.

## Real Examples

- **TikTok**: Target: Reduce misinfo shares. Barrier: Fast hot state. Intervention: Friction → -24%.
- **One Medical**: Behavior: Book appt in onboarding. Barriers: Choice/time. Benefits: Immediate answers. Quiz + recs → +20%.
- **FinTech Budgeting**: Demand high, impact 0% (too many steps).
- **Study**: Bank sync framing "Complete step" → taps completion bias.

## Incentives Check

Align teams: KPI on specific behavior (not logins/outcomes). Use annual+ horizons to avoid predatory shorts.

Apply 3Bs to user query immediately. Iterate via tests. Reference Irrational Labs bootcamp/newsletter for depth.
