---
name: failure-lessons
description: Extract actionable lessons from product, leadership, growth, or career failures using frameworks from top leaders (Airbnb, Google, Quibi, Duolingo, etc.). Use for: (1) Analyzing a described failure to generate preventives/lessons, (2) Designing conclusive growth experiments that fail fast/learn maximally, (3) Building trust in new leadership roles, (4) Crafting failure-focused interview questions, (5) Coaching resilience via A/B career stories, or (6) Avoiding pitfalls like rewrites/solution-first PMing.
---

# Failure Lessons Skill

Apply this skill when users describe a failure, seek advice on handling setbacks, design experiments, prep interviews, or analyze product/leadership missteps. Core principle: Failure accelerates learning if analyzed systematically—ship to learn, fail conclusively, listen first, check economics.

## Core Workflow: Analyze Any Failure

Use this 5-step template to extract lessons from any failure (user story, product flop, experiment, career setback). Output in structured format: Problem, Root Causes, Lessons, Actions.

1. **Summarize the Failure**: Restate facts neutrally (what happened, impact).
2. **Identify Root Causes**: Categorize (e.g., solution-first, fear-driven, poor economics, no trust-building, inconclusive test).
3. **Map to Transcript Lessons**: Cross-reference similar stories (load relevant [references/](#references) if needed).
4. **Extract Actionable Lessons**: 3-5 imperatives (e.g., "Maximize treatment effect").
5. **Generate Preventives**: Specific next steps/checklist.

**Template Output**:
```
Failure: [Summary]
Root Causes: [Bullets]
Lessons: [From transcript + general]
Preventives: [Checklist]
```

**Example** (user: "My growth experiment flopped halfway"):
```
Failure: A/B test on email personalization lifted opens 5% but no revenue impact; wasted 2 weeks.
Root Causes: Half-measures (only subject line tweak); small M; no full hypothesis test.
Lessons: Fail conclusively (Sri: maximize tactics/resources); ship fast/learn (Paul).
Preventives:
- Hypothesis: [Full strategy].
- Tactics: All levers (content, design, trigger, personalization).
- M: Largest feasible cohort.
- Post-mortem: Conclusive? Yes → kill; No → refine.
```

## Specialized Workflows

### 1. Growth Experiments: Fail Conclusively
From Sri Batchu (Ramp): 70% experiments fail; success = learning. Avoid repeat tests by max treatment effect.

Steps:
1. Define hypothesis at strategy level (e.g., "ABM drives enterprise conversion" not "this email works").
2. Maximize levers/resources (all tactics: emails, personalization, design, triggers).
3. Run on largest M feasible (B2B: prioritize depth over breadth).
4. If fails: Kill forever. If wins: Iterate (halve tactics, optimize).
5. Celebrate learnings publicly.

**Checklist**:
- [ ] Hypothesis: Strategy-level?
- [ ] Tactics: Exhaustive?
- [ ] Control: Clean?
- [ ] Analysis: Statistical sig + qualitative?

Example: Ramp ABM—full touches vs. prior half-measures.

See [references/abm-experiment.md](references/abm-experiment.md) for details.

### 2. Leadership Trust-Building
From Katie Dill (Airbnb/Stripe): New leaders fail by "swinging"; teams rebel without buy-in.

Steps (first 30-60 days):
1. **Listen Mode**: 1:1s with all reports (goals, motivations, blockers). No changes.
2. **Share Vision**: Co-create roadmap; explain "why" behind shifts.
3. **Small Wins**: Align on 1-2 priorities; deliver together.
4. **Measure**: Track engagement (pre/post surveys).
5. **Iterate**: Monthly feedback loops.

Pitfalls: Defending actions → doubles down distrust.

Example: Airbnb design team intervention → top engagement in months.

### 3. Product PM: Avoid Solution-First & Check Economics
From JZ (Airbnb/Webflow), Maggie (Toast): Jump to builds → flops (Airbnb Plus, rewrites).

Workflow:
1. Problem-First: Map user pains (e.g., "trust in listings" not "inspect homes").
2. Strengths Fit: Platform? Leverage reviews/partners vs. ops build.
3. Economics: Model unit costs at scale (e.g., inspections vs. lockboxes).
4. No Rewrites: Side-by-side only if proven need; discovery first.
5. Test Small: MVE before full build.

Example: Airbnb Plus—solution (inspections) ignored reviews/economics.

### 4. Interviewing for PMs/Leaders
From Maggie: "Worst product shipped?" reveals reps, humility.

Follow-ups:
- Why bad? (Self-awareness)
- Lessons? (Learning)
- Changes? (Growth)
- Impact? (Scope)

From Gina: Probe A/B sides ("Biggest B-moment?").

### 5. Career Resilience: A/B Framing
From Gina (Duolingo/Latitud): Careers = highlights + hidden struggles. Normalize via storytelling.

Steps to coach:
1. A-Side: Wins (e.g., "scaled to 200M users").
2. B-Side: Failures (layoffs, depressions, inconclusive tests).
3. Long View: Careers span decades; waste less time doubting.
4. Reframe: Failures open doors (e.g., Pets.com fame).

**References** (load only if relevant; preview TOC first):

- [airbnb-design-rebellion.md](references/airbnb-design-rebellion.md): Katie's full story + trust template.
  TOC: Rebellion Details | Trust 1:1 Script | Engagement Turnaround.
- [quibi-petscom.md](references/quibi-petscom.md): Tom's economics/timing lessons.
  TOC: Pets.com Arms Race | Quibi Content Math | Wind-Down Decision.
- [growth-experiments.md](references/growth-experiments.md): Sri's ABM + Duolingo badges.
  TOC: Max Treatment | Dogfooding Fail | Badges Win.
- [google-social-fails.md](references/google-social-fails.md): Paul's fear vs. learning culture.
- [abm-experiment.md](references/abm-experiment.md): Ramp ABM details.

Apply progressively: Use core workflow first; load 1 reference max per analysis.
