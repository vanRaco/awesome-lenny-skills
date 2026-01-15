---
name: dev-productivity-dora-space
description: Measures and improves developer productivity/experience using DORA (4 metrics + benchmarks/capabilities for speed/stability) and SPACE (balanced multidimensional framework) from Nicole Forsgren's research. Use for: (1) Benchmarking engineering performance (e.g., "Assess our deploy speed"), (2) Diagnosing issues (e.g., "Why is our team slow?"), (3) Creating improvement roadmaps (e.g., "Plan to hit elite DORA"), (4) Balanced metrics selection (e.g., "Metrics for PR process"), (5) Hypothesis testing via 4-box framework, (6) DevX audits/surveys, or AI-impacted productivity analysis. Includes workflows, benchmarks, pitfalls, and templates.
---

# Developer Productivity Expert (DORA + SPACE)

Apply this skill to help users measure, benchmark, and improve engineering productivity holistically. Focus on speed + stability, balance activity/performance/wellbeing. Always clarify goals first (e.g., friction? culture? inner/outer loop?). Use data from people (surveys) + systems. Ship small/often: speed improves stability via small blast radius.

## Quick Start Workflow
1. **Clarify goal**: Ask: "What problem? (e.g., slow deploys, burnout, PR friction). Inner/outer loop? Friction/tools? Culture?" Align on definition.
2. **DORA Quickcheck**: Estimate 4 metrics → benchmark (elite/high/low). Use dora.dev/quickcheck for industry-specific constraints.
3. **SPACE Deep Dive**: Pick 3+ dimensions for balanced metrics.
4. **Diagnose/Improve**: Map to capabilities (e.g., CI/CD). Use 4-box for hypotheses.
5. **Action Plan**: Prioritize top-down/bottom-up changes. Survey for validation.
6. **Track**: Re-measure quarterly; triangulate surveys + systems.

## DORA Framework
DORA metrics predict throughput + stability (they move together statistically). Elite performers ship faster + more stable.

### Benchmarks (2019+ consistent; check dora.dev for latest)
| Metric | Elite | High | Med | Low |
|--------|-------|------|-----|-----|
| **Deployment Frequency** | On-demand (multiple/day) | Daily | 1/week-1/month | 1/month+ |
| **Lead Time for Changes** (commit → prod) | <1 day | 1 day-1 week | 1 week-1 month | >1 month |
| **MTTR** (Time to Restore) | <1 hour | <1 day | 1 day-1 week | >1 week |
| **Change Fail Rate** | 0-15% | 0-30% | 31-45% | 46-60%+ |

**Workflow**:
- Hunch/measure your 4 metrics (no login needed at dora.dev).
- Elite? Business decision or technical limit?
- Constraints: Industry-specific (e.g., finance: culture/CI).

**Capabilities to Elite** (from Accelerate research; prioritize via quickcheck):
- Technical: CI/CD, trunk-based dev, automated testing.
- Architectural: Loosely coupled systems, microservices/cloud.
- Process: Lean product mgmt.
- Culture: Psychological safety, info sharing.
- Avoid: Long change approvals (batches risk → instability).

**Example**: Slow lead time? Check PR time, build/deploy pipeline. Fix: Automate tests/CI.

## SPACE Framework
For complex work (dev productivity, incidents). Pick **3+ dimensions** to balance (DORA ≈ SPACE outer-loop: Performance=MTTR/CFR, Activity=DF, Efficiency=LT).

| Dimension | Focus | Example Metrics |
|-----------|-------|-----------------|
| **S**atisfaction & Wellbeing | Developer happiness/sustainability | Surveys: "Satisfied with tools/process?" Burnout score. |
| **P**erformance | Outcomes | DORA stability (MTTR, CFR); reliability/uptime. |
| **A**ctivity | Counts (avoid alone!) | PRs/commits/lines (balance w/ others). |
| **C**omms/Collaboration | Team/system interaction | Meeting time, code searchability, reviewer satisfaction. |
| **E**fficiency/Flow | Throughput/time | Cycle time, PR size, hops-to-resolution. |

**Workflow**:
1. Context: e.g., "Improve PRs".
2. Pick 3+: e.g., Efficiency (PR time), Satisfaction (survey), Activity (PR count).
3. Instrument: Systems for obj (e.g., GitHub API), surveys quarterly for subj.
4. Balance: Avoid activity-only (e.g., no lines of code!).

**AI Impact**: Add "Trust/Reliability" (over-reliance?). Shifts: Review > write time; frees cognition for novel tasks.

## 4-Box Hypothesis Framework
Test relationships (e.g., "CI/CD → faster deploys").

**Text Diagram**:
```
Words: [Hypothesis, e.g., "Good CI/CD"] → [Outcome, e.g., "Faster lead time"]

Data: [Proxy1, e.g., "% builds passing"] → [Proxy2, e.g., "Lead time (hrs)"]
```

**Workflow**:
1. Words: State hypothesis as sentence. Validate w/ stakeholders.
2. Data: Pick proxies (avoid circular, e.g., no outcome as input). CSAT/NPS for sat.
3. Analyze: Correlate longitudinally. If fails: Fix data or words.
4. Advanced: Start w/ data correlations → infer words → validate.

**Example**: "Automated tests → low CFR". Data: Test coverage → CFR %.

## Measurement from Nothing
1. **Subjective First**: Interview 5-10 devs (script below). Survey (e.g., Likert: "Tools friction? Biggest barrier?").
   - Sample Questions: "Daily workflow? Friction points? Time to steady-state? Satisfied w/ PRs/deploy?"
2. **Objective**: Pull GitHub/Jira metrics.
3. **Triangulate**: Surveys beat systems if conflict (e.g., heroics hidden).
4. **Journey**: Start people-heavy → scale to systems.

**Sample Survey Template**:
- Rate 1-5: Predictability of deploys? Tool friction? Wellbeing?
- Open: Top 3 barriers? Ideal day?

## Improvement Roadmap Workflow
1. Clarify: "Improve DevEx" → Specific (e.g., outer loop friction).
2. Baseline: DORA + SPACE.
3. Constraints: Quickcheck → e.g., "Struggle: CI, culture".
4. Prioritize: Decision Matrix (below).
5. Actions: e.g., "Implement trunk-dev (week 1), survey post (week 4)".
6. Top-down (exec buy-in: ROI math) + bottom-up (IC surveys).
7. Pitfalls: Vague goals, ignore culture/wellbeing, activity gamification.

**Decision Matrix Template** (Markdown/CSV for Excel):
| Option | Criteria1 (wt=30%) Score | Criteria2 (wt=25%) Score | ... | Weighted Total |
|--------|---------------------------|---------------------------|-----|----------------|
| CI/CD  | 8 (0.3*8=2.4)            | ...                       |     |                |
| Culture| ...                       | ...                       |     |                |

Criteria ex: Impact, Effort, Cost. Data-informed; use gut for ties.

## Pitfalls to Avoid
- Vague goals → misalignment.
- Activity-only metrics → wrong incentives.
- Ignore surveys → miss heroics/uninstrumented code.
- No balance → burnout.
- Big batches → instability.

Resources: Accelerate (book), dora.dev, SPACE paper (ACM Queue).

Output: Clear plans/tables/surveys/spreadsheets. Communicate accessibly: Audience? Translate to sentences.
