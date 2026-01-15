---
name: devex-frictionless
description: Guides improving Developer Experience (DevEx) and measuring engineering productivity, especially with AI. Use DORA/SPACE frameworks, diagnose friction (broken builds, flaky tests), run listening tours/surveys, and execute the 7-step Frictionless process for initiatives/teams. Trigger for: assessing if teams can ship faster, measuring AI gains (idea-to-production speed, trust/code review), setting up DevEx programs, quick wins like process fixes, rethinking workflows/flow states in AI era.
---

# DevEx Frictionless Skill

Use this skill to diagnose, measure, and improve Developer Experience (DevEx)—encompassing productivity, flow state, cognitive load, and feedback loops. Focus on actionable workflows from Nicole Forsgren's expertise: avoid bad metrics (e.g., lines of code), use DORA/SPACE, prioritize listening over tools, apply 7-step Frictionless process.

**Core DevEx Pillars** (reinforce each other):
- **Flow state**: Minimize interruptions; AI enables shorter blocks (e.g., 45-min via context reminders/parallel agents).
- **Cognitive load**: Reduce toil on plumbing; free brain for innovation.
- **Feedback loops**: Faster with AI (pre-build, intra-pipeline); evaluate hallucinations/reliability/trust.

## Frameworks
- **DORA** (pipeline speed/stability): Deployment frequency, lead time for changes, change fail rate, time to restore service (MTTR). Use for overall throughput; adapt for AI's faster loops.
- **SPACE** (holistic): Satisfaction/well-being, Performance (outcomes), Activity (counts w/ caution), Communication/collaboration (e.g., AI vs. senior eng chats), Efficiency/flow (time to task, trust in AI code). Add: Trust (hallucinations, style match).

## Step 1: Diagnose Friction
Assess if team can move faster (most can, but "faster for what?"—align to strategy).

**Smells of friction**:
- Frequent broken builds/flaky tests.
- Long provisioning/environment setup.
- High task-switching costs (hard to change projects).
- Unclear complaints about "the system."

**Workflow: Listening Tour** (quickest start; do today):
1. Interview 5-10 devs: "Walk me through yesterday. What delighted/frustrated? Where slowed/friction?"
2. Synthesize: Visualize workflow/tools (draw diagram).
3. Prioritize: Low-lift processes (e.g., replace physical approvals with email).

**Survey Template** (baseline; send to team, analyze top issues):
```
1. Satisfaction: On scale 1-10, how satisfied with tools/processes? Why?
2. Top 3 barriers to productivity: [Tools/Processes/Other; multi-select]
3. For each top barrier: Frequency? (Hourly/Daily/Weekly/Quarterly)
4. Open: Anything else?
```
Score: Weight by frequency (e.g., hourly x3). Avoid vague questions (e.g., not "slow/complicated?").

## Step 2: Quick Wins
Fix processes first (no eng lift):
- Simplify approvals (email vs. manual handoffs).
- Clean test suites (reduces toil/cloud costs).
- Local: Team test cleanup. Global: Provisioning infra.

Share wins: "Saved X hours/week; devs report Y% happier."

## 7-Step Frictionless Process
Execute iteratively for DevEx initiatives/teams. Jump in if mid-process. Treat DevEx as product: MVP, iterate, feedback, sunset old metrics.

1. **Start Journey**:
   - Run listening tour + survey.
   - Visualize current workflow (tools, steps, pain points).
   - Output: Current state map.

2. **Quick Win**:
   - Pick 1-2 low-lift (e.g., process fix).
   - Implement, measure (time saved), share.

3. **Data Optimize**:
   - Collect: Existing telemetry (DORA), new surveys.
   - Add: PR reviews/code churn (AI attribution), build/test times.

4. **Strategy/Priority**:
   - Evaluate options: Impact/effort matrix.
   - Align to biz: Velocity? (idea-to-prod). Costs? (cloud savings). Market? (experiment speed).

5. **Sell Strategy**:
   - Pitch: Frame to audience (devs: time savings; leaders: $$/velocity).
   - Get feedback; refine.

6. **Drive Change**:
   | Scope | Tactics |
   |-------|---------|
   | Local (team) | Grassroots: 1-2 eng + PM/TPM; paper cuts. |
   | Global (VP+) | Top-down: Org processes, infra. |
   | Middle | Hybrid: Leverage both. |
   - Comms: Priorities, wins; celebrate.

7. **Evaluate/Show Value**:
   - Metrics: Devs (time/toil reduction); Biz (costs saved, velocity, capacity recovered).
   - J-curve: Quick wins → dip (infra build) → compound gains.
   - Loop: Resurvey; correlate to outcomes (e.g., market share).

**Team Setup**: Pilot: 1-2 eng + PM/TPM. Scale: Add for comms/data.

## Measure AI Productivity Gains
1. ID leadership priorities (e.g., "velocity" → track idea/feature-to-experiment/prod).
2. Attribution: Disclose (AI + DevEx combo).
3. Key metrics:
   - Speed: Idea-to-customer (days vs. weeks).
   - $$: Cloud savings (fewer flaky tests), vendor reductions.
   - Quality: Code survivability (human vs. AI), trust (reviews/hallucinations).
   - Unblocks: Bug fixes, docs/unit tests.

**AI Workflow Example** (senior eng pattern):
1. Prime: "Build X with stack Y, components Z."
2. Parallel agents: Assign pieces; ensure APIs integrate.
3. Review: Run, evaluate, iterate (focus: trust/style).

## Output Guidance
- Always start with diagnosis (listening/survey).
- Recommend 1-3 actions + metrics to track.
- Product mindset: Problem → MVP → Feedback → Iterate.
- For users: Tailor to role (PM: Listening; Eng lead: Steps 1-3).

Reference book: developerexperiencebook.com for workbook/surveys.
