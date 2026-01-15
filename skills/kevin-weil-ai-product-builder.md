---
name: ai-product-builder
description: Workflows and best practices for building AI products from OpenAI CPO Kevin Weil: designing evals, lightweight roadmapping, vibe coding prototypes, model ensembles/fine-tuning, iterative deployment, model maximalism, human-analogy UX, high-agency teams. Use when planning AI features/products, prototyping with LLMs, evaluating model performance for use cases, optimizing ensembles, iterating rapidly on edges of model capabilities, or structuring AI teams/workflows.
---

# AI Product Builder

Extracted from Kevin Weil's insights (OpenAI CPO) on thriving in fast-changing AI: models improve every 2-3 months (smarter/cheaper/safer), so build on edges, iterate publicly, integrate evals/research from day 1. Core mindset: *Model maximalism* (minimal scaffolding, expect model leaps); *iterative deployment* (ship fuzzy, co-evolve with users); think via human analogies.

## Quick Start Workflow
For any AI product query:
1. **Clarify use case**: Identify fuzzy inputs/outputs, reliability needs (60%? Build scaffolds. 99%? Ship direct.).
2. **Design evals** (below) for hero scenarios.
3. **Prototype** via vibe coding.
4. **Select/ensemble models** (break tasks, fine-tune).
5. **Roadmap lightly**, ship iteratively.
6. **UX via humans**: Reason "How would a person do this?"

## 1. Design Evals (Core Skill for PMs/Builders)
Evals = unit tests/quiz for models on use cases. Build *with* product; hill-climb via fine-tuning. Caps AI potential until evals match intelligence multidimensionality.

**Steps**:
1. List 3-5 *hero use cases* (e.g., "Deep research: complex query -> week-of-work output").
2. Craft "golden" inputs/outputs (prompt, ideal response).
3. Test model; score (exact match, human-rater, LLM-as-judge).
4. Iterate: Fine-tune on failures; re-eval.

**Eval Template** (Markdown for reuse):
```
Use Case: [e.g., Competitive coding]
Prompt: [User query]
Expected: [Ideal output criteria: accuracy, creativity, format]
Model Output: [...]
Score: [0-1 or rubric: e.g., 95% factual, 80% efficient]
Fix: [Fine-tune data: more examples]
```

**Example** (Deep Research):
- Input: "Analyze Q1 revenue trends across 5 markets."
- Golden: Structured report w/ sources, gaps identified, 30min compute.
- Eval: Fact-check 99%, depth > human week.

Reference patterns in body only; load as needed.

## 2. Lightweight Roadmapping
Plans useless; planning helpful. Quarterly: Review past/learnings/deps; align thematically; go bottoms-up.

**Quarterly Outline Template**:
```
Past Q: Wins [ ], Learnings [ ], Misses [ ]
Themes: [e.g., Agentic tools, Multimodal]
Teams/Deps: [Infra X, Research Y]
Hero Bets: [1. Deep research evals; 2. Vibe code demos]
Metrics: [Eval scores up 20%, WAU +50%]
```

Expect 50% change; throw out mid-Q.

## 3. Prototype with Vibe Coding
Rapid POCs/demos > Figma. Use Cursor/Windsurf/GitHub Copilot: "Hands-off wheel."

**Steps**:
1. Prompt: "Build todo app w/ React; add AI autocomplete."
2. Accept suggestions (tab/tab); fix errors: Paste compile err -> "Fix."
3. Test/tweak: "Add drag-drop; vibe this UI."
4. Iterate 30min -> shareable demo.
5. Voice: Use Whisper for talk-to-code.

**Example Prompt**: "Vibe code a canvas for AI reasoning traces: show subheadings, progress like human thinking."

## 4. Model Strategies: Ensembles & Fine-Tuning
Break problems; specialize (not generic calls). Like human teams: fine-tuned skills + ensemble.

**Ensemble Workflow**:
1. Decompose: [Task1: Quick check (o1-mini, cheap/fast); Task2: Reasoning (o3, deep); Task3: Creative (fine-tuned)].
2. Fine-tune: Feed 1k+ examples (problem/good-answer).
3. Poor-man's: Prompt w/ 3-5 examples.
4. Integrate: Orchestrate outputs.

**Example Breakdown** (Customer Support):
```
Task | Model | Why
Quick FAQ | 4o-mini | Fast/cheap
Complex | o1 | Reasoning
Escalate | Fine-tuned on tickets | 95% auto-resolve
```

## 5. Iteration & Shipping
- **Bottoms-up**: Empower ENG/PM/Design/Research teams (PM-light: 1 PM:10+ ENG).
- **Ship fast**: No review gates; mistakes OK (rollback). Naming/product imperfect? Iterate.
- **Maximalism**: Edge cases work "barely"? Ship; models leap in months.

## 6. High-Agency Team Guidance
Hire/train: Ambiguity-tolerant, decisive, influential (no micromanage). PMs: Earn trust via execution; defer innovate, decide ties.
- Ratio: PM-light; product-focused ENG.
- Integrate: Researchers per team for fine-tuning/evals.

## 7. UX/UI via Human Analogies
Reason: "How would a human handle?" Wins intuition.

**Examples**:
- Reasoning wait (20s): "Good Q... [think]" + summaries (not babble/slider).
- Chat interface: Universal (talk nuances); add prescribed UIs for high-volume.
- Group models: Like brainstorming.

## 8. Prompting Best Practices
- **Examples**: 3-5 (poor-man's fine-tune): "Ex1: Q->A. Ex2: Q->A. Now: [your Q]"
- **Roles**: "You are world's best [marketer/Einstein]. Answer:"
- **Career stakes**: "Critical to career" boosts (mindset shift).

Apply progressively: Start high-level; dive per user need (e.g., "Focus on evals"). Output: Actionable plans/prototypes w/ templates. Always: Optimism – today's models worst forever; build forward.
