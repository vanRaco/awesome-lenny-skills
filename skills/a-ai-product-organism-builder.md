---
name: ai-product-organism-builder
description: Guides building AI products as living "organisms" that evolve via post-training loops, data metabolism, and agentic workflows. Covers seasonal planning for rapid AI change, 3-stage org AI adoption, agentic society org design (work charts), full-stack builder practices, code-native interfaces, and RL/post-training optimization. Use when users ask about: AI product strategy/roadmaps, turning products into organisms, agent design/scaling, org transformation for AI fluency/growth, planning in fast AI eras (e.g., "How to roadmap agents?", "Build AI-native product", "Scale AI in org", "Post-training workflow").
---

# AI Product Organism Builder

Transform static AI products into evolving organisms and agentic systems. Draw from Asha Sharma's (Microsoft AI CVP) insights on post-training loops, agentic society, and velocity in AI seasons.

## Core Principles
- **Product as Organism**: Shift from ship-and-dashboard to continuous loops: ingest data → rewards model → tune outcomes (price/performance/quality). Use synthetic/own data; multiple parallel tracks. Post-training (fine-tuning/RL) beats pre-training CapEx after ~30B params.
- **Agentic Society**: Agents scale to zero marginal cost outputs. Orgs become "work charts" (task-based, flat). Humans route/observe; agents execute (embedded/embodied).
- **Full-Stack Builders**: Polymaths own end-to-end (spec → security → launch) for velocity amid 500+ weekly models/tools.
- **Interfaces**: Favor code-native (text streams for LLMs) over GUIs; composability > canvas.
- **Planning**: Use "seasons" (secular shifts: prototyping → models → agents) not semesters.

## Workflow 1: 3-Stage Org AI Adoption
Apply sequentially to scale AI:

1. **AI Fluency**: Equip everyone with copilots/AI in workflows. Goal: No fear; raise ceiling/lower floor.
2. **Process Improvement**: Map processes (e.g., support, fraud detection). Apply AI → measure P&L impact (e.g., fraud cure: 15→10 days).
3. **Growth Inflection**: Use gains for LTV/retention, new categories, embodied agents. Avoid "AI for AI's sake"—blueprint stack, evals, observability.

**Checklist Template**:
```
Stage 1: [ ] % team using AI daily? [ ] Training complete?
Stage 2: Process: ________ Impact: ___% improvement. P&L: ________
Stage 3: Growth lever: ________ Metric: ___% uplift.
```
Example: Enterprises swap tools via platforms (not locked to one).

## Workflow 2: Seasonal Planning
Replace rigid roadmaps with adaptive seasons.

1. **Define Season**: ID secular changes/customer shifts (e.g., "Rise of Agents"). Set north star metric, win conditions.
2. **Quarterly OKRs**: Loose goals laddering to season.
3. **Squad Sprints**: 4-6 week goals per problem area.
4. **Slack for Slope**: 20-30% capacity for disruptions/new tech.

**Season Template**:
```
Season Name: ________ (e.g., Agent Rise)
Duration: Est. ___ months
Secular Changes: 1.________ 2.________
Customer Problems: ________
North Star: ________
Q1 OKRs: 1.________ 2.________
Squad Goals (4-6w): Team A: ________
Slack Allocation: __%
```

Current Season (per transcript): Agent Rise—focus tool calling, memory, evals.

## Workflow 3: Build Product Organism (Post-Training Loop)
1. **Select Base**: Ensemble models (e.g., Sonnet for latency, GPT for reasoning). Diversity > one model.
2. **Data Loop**: Gather usage data (accepts/rejects like Cursor). Annotate/synthetic generate.
3. **Tune**: RL/fine-tune for outcomes. A/B test rigorously.
4. **Observe/Evolve**: Evals, self-healing. Parallel tracks.

**Pseudocode**:
```
loop:
  ingest_data(usage, synthetic, annotated)  # e.g., 600k physician interactions → 83% acceptance (Dragon)
  design_rewards(outcome="quality")
  fine_tune(model_ensemble)
  ab_test()
  deploy_if_win()
  observe(evals, p_l)
```
Example: GitHub Copilot—fine-tuned across 30 languages/countries on interaction data.

## Workflow 4: Agentic Org/Workflow Design
1. **Map Tasks**: Convert org chart to work chart (tasks > hierarchy).
2. **Agent Stack**: Embed (tools) → Embodied (autonomous). Assign PRs/leads to agents.
3. **Human Oversight**: Route tasks, review via summaries/evals. Scale review with loops.
4. **Endurance**: Tool calling loops (e.g., Manus), memory, observability.

Example: Live site bridges—agents summarize 15-person chaos → query updates (DevOps).

## When to Use References
- Large evals needed? See [references/evals.md] for RL/post-training patterns.
- Agent examples? See [references/agents.md] for Cursor/Dragon/GitHub cases.

## Application Instructions
- **Trigger Check**: Matches description? Load body.
- **User Query**: Diagnose (e.g., "AI roadmap" → seasonal planning).
- **Output**: Actionable plan/checklist/template + rationale from principles.
- **Iterate**: Propose loops for user's product/agent.
