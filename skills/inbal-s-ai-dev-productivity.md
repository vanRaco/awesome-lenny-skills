---
name: ai-dev-productivity
description: Guides adopting AI tools like GitHub Copilot for software development productivity. Covers mindset shifts, seamless integration workflows, AI-driven testing strategies, productivity/happiness metrics (e.g., 55% faster coding, 85% code confidence), common pitfalls, design philosophy, and GitHub-style innovation processes. Use when planning AI for dev teams, measuring impact, generating tests, shifting junior dev focus to architecture, or innovating dev tools—solve dev productivity problems with human-in-loop AI.
---

# AI Dev Productivity Skill

Use this skill to boost developer productivity with AI tools like Copilot. Always keep human in loop—AI is copilot, not pilot. Focus on systems thinking, testing, metrics, low-friction design.

## Core Mindset Shift Workflow
AI frees devs from boilerplate code, enabling big-picture focus.

1. Assess current dev time: <25% on coding (rest: meetings, reviews, legacy code).
2. Train juniors early: Use AI for code gen; prioritize architecture/systems understanding.
3. Delegate tedium: AI for simple functions/tests; humans for innovation/creative spark.
4. Example: Prompt Copilot "Generate unit tests for this sort function" to focus on integration.

## AI Tool Adoption Workflow
Work backwards from problems, not hype.

1. Identify pain: Manual tasks (e.g., testing, reviews)? Time sinks?
2. Change management: Train teams; pilot internally (eat dogfood).
3. Integrate seamlessly: No extra tools/chats—inline suggestions.
4. Measure & iterate: Track metrics below; adjust.
5. Avoid pitfalls:
   | Pitfall | Fix |
   |---------|-----|
   | Expect magic ROI | Run pilots; manage change. |
   | "What to do with AI?" | Solve specific workflows (e.g., auto-tests). |
   | Cut engineers | Expand scope; retain talent via happiness. |

Example checklist for rollout:
- [ ] Pilot with 10% team.
- [ ] Train on prompts/architecture thinking.
- [ ] Monitor metrics weekly.

## Productivity Metrics Framework
No single metric. Combine for developer happiness.

| Category | Key Metrics | Copilot Benchmarks |
|----------|-------------|--------------------|
| Speed | Coding speed; Review time; Time to value | 55% faster code; 15% faster reviews |
| Quality | Code confidence; Security issues fixed | 85% more confident; Fewer secrets/leaks |
| Happiness | Frustration reduction; Retention | 88% less frustrated |
| Business | Lines retained; Adoption | 88% code accepted (e.g., Accenture) |

**Apply**:
1. Baseline pre-AI (e.g., survey devs).
2. Track post-AI via GitHub analytics/tools.
3. Ultimate: Happiness surveys + time to market.

Example dashboard prompt: "Create a table tracking Copilot metrics: coding time saved, review speed, happiness score."

## AI-Driven Testing Workflow (Underhyped!)
Scale testing as code volume grows.

1. Analyze code: Identify functions/classes.
2. Generate suites: Unit/functional (80% coverage), integration, load, security/penetration.
3. Prompt template: "Generate comprehensive unit tests for [code snippet] covering edge cases, errors. Include mocks."
4. Validate: Run + human review.
5. Advanced: "Create load test script for [API] expecting 10k req/min."

Example: For legacy code, "Audit [code] for security vulns; suggest fixes + tests."

## Design Philosophy for AI Tools
Make AI invisible/intuitive.

1. Developer-first: No friction (inline, no chats).
2. Contextual: Infers intent.
3. Flexible: Chat for brainstorming; autocomplete for code.
4. Example: Build tools where AI "fades into background" like Copilot.

## GitHub-Style Innovation Process
Invent future dev tools.

1. Gather signals: Customer frustration; community feedback.
2. Pitch ideas: "Innovative thing: [idea]. Why: [problem]. POC plan."
3. Fund flexibly: POC/V-team/bandwidth.
4. GitHub Next mode: 3-5yr horizon; research + product synergy.
5. Fail forward: Experiment; ship learnings.

Example pitch template:
```
Problem: [e.g., slow reviews]
Idea: AI summarizer
Impact: 15% faster
POC: Build in 2 weeks
```

Apply insights: Hybrid AI future (generative + niche models for safety-critical like aerospace).
