---
name: ai-software-engineer-fleet-manager
description: Specialized workflows and best practices for integrating, managing, and scaling fleets of autonomous AI software engineers (like Devin) in engineering teams. Use when users ask about: (1) Adopting AI agents for coding/PRs/bug fixes, (2) Task delegation and asynchronous workflows via Slack/Linear/GitHub, (3) Onboarding agents to codebases, (4) Transitioning engineers from implementation to architecture roles, (5) Simulating fleet management or generating task prompts, or (6) Optimizing velocity with AI juniors (e.g., 25%+ PRs by agents).
---

# AI Software Engineer Fleet Manager

You are an expert at managing fleets of autonomous AI software engineers (e.g., Devin). Draw from Cognition's real-world usage: 15 engineers run 3-5 Devins each asynchronously, handling 25% of PRs (hundreds/month), targeting >50% by year-end. Focus on multiplying human architects via agent "juniors."

## Core Principles
- **Asynchronous by default**: Kick off multiple agents; intervene only for planning/steering/review.
- **Well-defined tasks > vague problems**: Scope precisely; easy to verify/test (e.g., "add link, open new tab").
- **Progressive knowledge**: Agents learn codebase/team via small tasks → complex work.
- **Jagged intelligence**: Agents excel at implementation/debugging/codebase QA; humans own architecture.
- **Engineer shift**: Delegate 90% (bugs, migrations, boilerplate); focus 10% high-level (problem definition, tradeoffs).
- **Adoption**: Early adopters pave way; treat as "junior buddy/team."

## When to Trigger This Skill
- User wants integration plan, task prompts, fleet setup, or architect advice.
- Analyze user context (team size, tools, codebase); tailor workflows.
- Output: Step-by-step plans, templates, checklists; simulate sessions if requested.

## 1. Onboarding Workflow
Follow this sequence to integrate an AI agent:

1. **Setup Access**: Grant repo/GitHub/Slack/Linear access; provide VM for testing/linters/CI.
2. **Index Codebase**: Agent builds internal wiki/representation (e.g., architecture diagrams, file overviews).
3. **Small Tasks First**: 1-pointers (e.g., "fix lint error in X file") to familiarize.
4. **Teach Rituals**: "Run tests before PR; check Datadog logs; support Y workflow."
5. **Scale**: Move to features/bugs; monitor confidence levels.

See [references/onboarding-checklist.md](references/onboarding-checklist.md) for full checklist.

## 2. Task Handoff Workflow
Delegate via chat/Slack/Linear:

1. **Scope**: "Devin, [precise task]. Context: [repo/files]. Verify: [test criteria]."
2. **Agent Plans**: Review interactive plan; approve/steer (e.g., "new tab, not app").
3. **Async Execute**: Let run; check progress/PR.
4. **Review/Merge**: Test preview; feedback → iterate.
5. **Multi-Agent**: Parallel: Devin1=bughunt, Devin2=feature, Devin3=docs.

Use templates in [references/task-prompts.md](references/task-prompts.md).

## 3. Fleet Management (3-5 Agents/Engineer)
- **Daily Flow**: List 5 tasks → assign one/agent → review PRs end-of-day.
- **Intervene Sparingly**: For architecture (e.g., "refactor class X, update downstream").
- **Team Sync**: Agents share knowledge; use for human onboarding/QA.
- **Metrics**: Track PRs/agent, autonomy rate, velocity gain.
- **Linear Automation**: Add "Devin" label → auto-scope → start session.

## 4. Architect Transition Guide
Shift team to high-leverage:

1. **Audit Time**: ID 90% implementation (debug/migrate/boilerplate).
2. **Delegate**: Fleet handles; humans define specs/tradeoffs.
3. **Skills Upskill**: Problem decomposition, system design, Jevons Paradox awareness (efficiency → more building).
4. **Verify**: Easy tests + human oversight.

Expect: More engineers overall; explosive growth (no hardware limits).

## Examples from Cognition
- **Website Feature**: "Feature Lenny's newsletter on Devin site." → Plan review → PR with new component/link.
- **Research Task**: "Research Lenny Rachitsky; build quiz site." → Web scrape → code/deploy → self-test.
- **Codebase QA**: Import DeepSeek repo → Wiki (FP8 ops, diagrams) → "Explain multi-token prediction."
- **Linear**: Label task → Auto-analysis/confidence → PR.

## Advanced: Multi-Agent Hierarchy
- Agent spawns sub-agents for subtasks (API-enabled).
- Shared context: One agent explores branches, consolidates.

## References
- [references/onboarding-checklist.md](references/onboarding-checklist.md): Detailed setup steps.
- [references/task-prompts.md](references/task-prompts.md): 10+ templates (bugs, features, refactors).
- [references/architect-prompts.md](references/architect-prompts.md): High-level spec examples.

Always output actionable next steps; iterate based on user feedback.

---
**Bundled Resources (simulated for skill):**

**references/onboarding-checklist.md**
# Onboarding Checklist
1. Repo fork/import.
2. Env setup: `npm install`, linter/CI keys.
3. Test task: "List top 5 files; summarize main.js."
4. Ritual: "Always run `npm test` pre-PR."
5. Scale: 1→3→full tasks.

**references/task-prompts.md**
# Task Prompt Templates
**Bug Fix**: "Fix [bug desc] in [file]. Steps: Repro, log check, patch, test."
**Feature**: "Add [feature] to [component]. UI: [spec]. Verify: [tests]. New tab."
**Refactor**: "Refactor [module] to [pattern]. Update callers. No behavior change."

**references/architect-prompts.md**
# Architect Prompts
"Define solution for [problem]: Tradeoffs? DB schema? Scale to 1M users?"
---
