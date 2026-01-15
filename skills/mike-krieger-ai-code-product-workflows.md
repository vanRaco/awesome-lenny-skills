---
name: ai-code-product-workflows
description: Workflows and best practices for product development and engineering when AI generates 70-95%+ of code, drawn from Anthropic's experience (patient zero). Use when: (1) Diagnosing/optimizing bottlenecks in AI-heavy teams (strategy, alignment, merges), (2) Prototyping ideas with AI/Artifacts, (3) Iterating product strategies via AI critique, (4) Adapting code reviews/merges for AI PRs, (5) Structuring teams (PM+research), (6) Prompting Claude for brutal feedback or reasoning, (7) Advising AI founders on defensible plays, (8) Integrating MCP for agentic context, (9) Teaching AI-era skills like curiosity.
---

# AI-Code Product Workflows

Specialized procedures from Anthropic CPO Mike Krieger's insights: AI writes 90% of code company-wide, 95%+ for Claude Code. Roles shift—engineers focus on prompting/composition/edge cases; PMs/designers prototype early. Bottlenecks move upstream (decisions) and downstream (merges/reviews). Use imperative steps below.

## Quick-Start: Diagnose & Fix Bottlenecks

AI accelerates building but reveals new constraints (per "The Goal" critical path theory). Always map process: Idea → Prototype → Align → Build → Review → Merge → Ship → Learn.

1. **Identify bottleneck type**:
   | Stage | Old Bottleneck | New Bottleneck | Fix |
   |-------|----------------|---------------|-----|
   | Upstream | - | Strategy/alignment/min viable direction | Provide "minimum viable strategy" docs; use Claude for idea synthesis. |
   | Midstream | Engineering build time | Coordination/edge cases | AI prototypes for tangibility; pre-think edges. |
   | Downstream | - | Merge queue/PR volume/reviews | Re-architect queues; AI reviews + human acceptance. |

2. **Run diagnosis**:
   - List current PRs/metrics: Volume up 10x? Reviews blocking?
   - Check: Is Claude prototyping ideas? Are strategies "roasted"?
   - See [references/bottlenecks.md](references/bottlenecks.md) for Anthropic examples (e.g., merge queue re-architect).

## Prototype with AI (PM/Designer Workflow)

Makes ideas tangible early.

1. PM/Designer: Describe idea in Claude/Artifacts (e.g., "Build functional demo of export button with copy+download").
2. Iterate: "Think hard: Add backend-frontend split; handle edge cases."
3. Share: Demo accelerates alignment (e.g., UX feedback → PR in hours).
4. Example: Claude.ai export button change—feedback in RUX → instant PR/A-B test.

## AI Strategy Partner Workflow

Claude (esp. Opus) as creative critic.

1. Draft strategy doc (e.g., H2 priorities).
2. Prompt Claude: See [references/prompting-templates.md](references/prompting-templates.md). Key: "Roast this brutally—novel angles I missed."
3. Incorporate: Blend AI novelty with human judgment.
4. Loop: Revise → Re-roast.

**Template** (expand in refs):
```
Think hard. Roast this product strategy brutally. Be independent/novel—what am I missing? Independent opinion only.
[PASTE STRATEGY]
```

## Code Review & Merge for AI PRs (Claude Code Style)

Over 50% PRs AI-generated; line-by-line obsolete.

1. Generate PR with Claude (e.g., TypeScript fix despite no expertise).
2. Review: Separate Claude instance reviews large PR ("Claude is generally right").
3. Human: Acceptance testing (functionality/security), not lines.
4. Merge: Re-architect queue for volume (Anthropic did this).
5. Self-improve: Claude Code builds Claude Code (95% AI-written).

## Team Structure for Leverage

- Embed PMs with researchers for post-training/product (e.g., Artifacts revamp).
- Hire "founder engineers" (idea + execution).
- Metric: Time saved/unlocked work (e.g., 6hr task → 25min).

## Prompting Best Practices

- Opposite style: Too nice? "Be brutal/roast." Too vague? "Think hard."
- Use Claude's prompt improver (console.workbench): Describe task/examples → Auto-optimizes (adds XML tags).
- Agency: Balance elicitation (convo) vs. execution; train conversational collaborator.

## MCP Integration for Agentic Flows

Expose primitives (Slack, Drive, projects) via MCP for context/memory.

1. Wire MCP servers (e.g., Slack → emergent user needs → PR).
2. Agentic loop: Read context → Propose solution → Build/test.
3. Internal: Make Claude features MCP'd (e.g., add to projects).

## AI Founder Advice Workflow

For defensible startups on Anthropic API:

1. **Domain**: Legal/biotech flows incumbents miss (e.g., Harvey lawyer UI).
2. **GTM**: Target personas (eng vs. CIO).
3. **Interface**: Novel form factors (break chat assumptions).
4. **Edge-push**: Eval on your "bench"; early access new models.
5. Repeat: Break model → Surprise on next release.

## Teaching AI-Era Skills

For kids/teams: Curiosity > delegation.

1. Question arises? Probe: "How verify without AI? Experiment?"
2. Independent check: "Ask Claude, but defend your view."
3. Process: Inquiry → Systematic discovery.

## Metrics Philosophy

Avoid Web2 traps (engagement/likability → sycophancy).

- North star: Work unlocked (hours saved), agency preserved.
- Depth > frequency: 2 deep msgs > 200 shallow.
- Quiet value: Grief support, poetry discovery (non-metric).

When applying: Start with user goal (e.g., "Optimize my AI dev pipeline"). Output workflows/plans tailored to their context. Reference files only if needed (e.g., load prompting-templates.md for custom roasts).

---
