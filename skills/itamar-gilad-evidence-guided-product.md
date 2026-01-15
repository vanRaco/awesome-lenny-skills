---
name: evidence-guided-product
description: Evidence-guided product development using GIST framework (Goals, Ideas, Steps, Tasks), ICE prioritization (Impact, Confidence, Ease), Confidence Meter for idea scoring, metrics trees, and validation ladders. Use when users need to: (1) Set clear goals/North Star metrics and decompose via metrics trees, (2) Prioritize ideas objectively avoiding opinion battles, (3) Plan low-cost validation steps (fake door tests, Wizard of Oz, A/B experiments), (4) Build dynamic GIST boards for team alignment and outcome roadmaps, (5) Shift from opinion-based to evidence-driven processes, or (6) analyze product failures/successes like Google+ vs. Gmail tabs.
---

# Evidence-Guided Product Development

Apply the GIST framework to build high-impact products amid uncertainty. GIST breaks product work into Goals (define success), Ideas (hypothesize solutions), Steps (validate via build-measure-learn), Tasks (execute via tools like Jira). Use for roadmapping, prioritization, discovery, delivery. Balance speed with evidence: invest based on confidence, learn early/cheaply.

## Quick Start Workflow
1. **Assess context**: Identify pain (e.g., unclear goals? Idea debates? Delivery focus? Disengaged teams?). Start at that GIST layer.
2. **Set Goals**: Define North Star metric + top KPI. Build metrics tree.
3. **Generate/Score Ideas**: List ideas. Score with ICE + Confidence Meter.
4. **Plan Steps**: Map validation ladder per top ideas.
5. **Build GIST Board**: Visualize for team. Iterate bi-weekly.
6. **Execute & Learn**: Run steps, update board, pivot/kill based on evidence.

Reference [confidence-meter.md](references/confidence-meter.md) for scoring. Use [gist-board-template.md](assets/gist-board-template.md) as starting board.

## Goals Layer
Define end-state: Value delivered (North Star metric) vs. captured (top KPI, e.g., revenue).

- **North Star**: Measures core user value (e.g., WhatsApp: messages sent; Airbnb: nights booked).
- **Build Metrics Tree**: Decompose mathematically. NSM tree (user value levers: acquisition -> activation -> retention -> etc.). KPI tree (business levers).
  1. List factors impacting NSM/KPI.
  2. Funnel/decompose (e.g., NSM = users * usage frequency).
  3. Assign team ownership to sub-metrics.
  4. Use for impact estimation, alignment, team topology.

Example (Productivity Suite):
```
NSM: Documents created/month
├── Active users
│   ├── New users * Activation rate
│   └── Retained users * Engagement
└── Documents/user/month
    └── Feature adoption
```

See [metrics-tree.md](references/metrics-tree.md) for templates/examples (Airbnb, Amplitude).

Tie to OKRs: Use trees + mission for objectives/key results. Prefer outcomes over outputs.

## Ideas Layer
Prioritize rationally vs. opinions/politics.

- **Score with ICE** (1-10 scale each; multiply or average for total):
  | Component | Definition |
  |-----------|------------|
  | **Impact** | Expected lift on goals (NSM/KPI/sub-metric). Gut, calc, or tests. |
  | **Confidence** | Evidence strength (use Confidence Meter). |
  | **Ease** | Inverse effort (time/resources). |

Example Spreadsheet:
| Idea | Impact | Confidence | Ease | ICE Score |
|------|--------|------------|------|-----------|
| Onboarding wizard | 8 | 4 | 6 | 19.2 |
| AI summaries | 9 | 2 | 3 | 5.4 |

- **Confidence Meter**: Rate 0-10 based on evidence class (opinions=0.1; data=3-5; tests/experiments=7-10). Tie investment: Low confidence → cheap steps; high → build.

Load [confidence-meter.md](references/confidence-meter.md) for full scale + Gmail tabs example (manual prototype boosted confidence).

Kill low-ICE ideas objectively: "Great idea, but these score higher."

## Steps Layer
Validate assumptions via ladder (cheap → expensive). Learn/build simultaneously.

```
Assessment → Fact-Finding → Tests (Fake It) → Tests (Rough) → Experiments → Release
```

1. **Assessment**: Align to goals? ICE? Assumption map risks.
2. **Fact-Finding**: Data dive, surveys, interviews, competitor analysis.
3. **Tests**:
   - Fake: Fake door, smoke test, Wizard of Oz (manual backend, e.g., Gmail tabs: HTML facade, manual sort).
   - Rough: Usability on mockups/prototypes, early adopters, dogfooding ("fish food" on team).
   - Polished: Previews, betas, labs.
4. **Experiments**: A/B, multivariate (control group).
5. **Release**: Staged/holdback, monitor, rollback.

Per idea: Pick 2-3 initial steps. Parallelize if possible. Success → next; fail → pivot/kill.

See [gist-steps.md](references/gist-steps.md) for full ladder + Gmail tabs Wizard of Oz details.

## Tasks Layer
Align delivery teams via **GIST Board** (per team/quarter).

1. Copy 1-4 team Key Results (from Goals).
2. List 3-5 top Ideas (team picks via ICE).
3. Map 2-3 Steps per idea (learning milestones).
4. Bi-weekly: Review progress, update (add/kill ideas/steps).

Use [gist-board-template.md](assets/gist-board-template.md):
```
Goals | Ideas | Steps
-----|-------|------
KR1: Onboarding <2 days (5.5 now) | Wizard | 1. Usability mockups<br>2. Prototype test<br>3. A/B
KR2: ... | AI summaries | 1. Interviews<br>2. Fake door
```

Switch to outcome roadmaps (e.g., "Grow India usage 20% by Q4"). Delivery mode only for high-confidence ideas.

## When to Use This Skill
- Trigger on product/PM queries: "Prioritize features", "Build roadmap", "Validate idea X", "Fix misaligned team", "Metrics for Y".
- Analyze examples: Google+ (opinion failure: high belief, no tests) vs. Gmail tabs (evidence success: prototypes → 85% adoption).
- Scale by stage: Startups (PMF iteration), Growth (systematic ICE), Scale (full GIST boards).
- Iterate: After use, note gaps (e.g., "Add strategy blob?").

For strategy/vision: Use GIST tools externally. Start small: Pick 1 layer (e.g., Confidence Meter for debates).
