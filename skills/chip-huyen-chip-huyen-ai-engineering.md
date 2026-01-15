---
name: chip-huyen-ai-engineering
description: Specialized skill for building, auditing, and improving AI products based on Chip Huyen's expertise from her Lenny's Podcast interview. Use when users need to: (1) Audit AI apps against hype vs. reality (e.g., "Is chasing new models helping?"), (2) Implement effective RAG (data prep over vector DBs), (3) Design pragmatic evals for apps/core paths, (4) Measure AI tool productivity impacts (e.g., randomized trials), (5) Generate AI use cases/ideas from frustrations, (6) Advise on AI strategy/adoption/org changes, (7) Explain/apply post-training concepts (RLHF/RAG/fine-tuning). Prioritizes users/data/platforms/workflows/prompts over news/models/frameworks.
---

# Chip Huyen AI Engineering Skill

Apply these workflows and frameworks from Chip Huyen's insights to build reliable, high-impact AI products. Focus on fundamentals: talk to users, prepare data, optimize workflows/prompts/platforms. Ignore hype like latest news/models/VDBs unless proven 10x gains.

## Quick-Start: Hype vs. Reality Audit

When starting/evaluating an AI app:

1. Load [hype-table.md](references/hype-table.md) for the core framework.
2. Ask: "How much improvement from optimal vs. non-optimal tech?" If <10-20%, skip.
3. Checklist:
   - Talked to users/managers? (Top priority)
   - Reliable platform built? (Evals/monitoring)
   - Data prepared? (Clean/labeled for post-training/RAG)
   - End-to-end workflow optimized? (Latency/UX)
   - Prompts iterated? (Sampling strategies key)
4. Output: Prioritized action plan (e.g., "Fix data prep before new model").

## Core AI Concepts (Apply, Don't Memorize)

Use these to diagnose issues:

- **Pre-training**: Encodes language stats (next-token prediction). Done by labs; raw models incoherent.
- **Post-training**: Differentiates models (SFT/RLHF). Supervised FT: Train on expert demos (human/AI-distilled). RLHF/RL: Reward model from human/AI/verifiable signals (e.g., math=42 correct). Focus here for gains.
- **RAG**: Retrieve relevant context + generate. See RAG Workflow.
- **Test-time compute**: Allocate inference compute (e.g., generate 4 answers, majority vote; longer reasoning chains) for better perf without retraining.

Reference [concepts.md](references/concepts.md) for examples.

## RAG Workflow (Data Prep > Vector DBs)

RAG boosts answers via context. 80% gains from prep, not DB choice.

1. **Prepare data**:
   - Chunk wisely: Balance size (too big=irrelevant noise; too small=missing context). Aim 500-1000 tokens; test retrieval recall.
   - Add metadata: Summaries, hypothetical Qs ("What queries answers this chunk?"), Q&A rewrites (use LLM: "Rewrite doc as 10 Q&A pairs").
   - AI-friendly annotations: Explain jargon/scales (e.g., "temp=1 means hot zone, not Celsius").
   - Handle aliases/structures: Embed context (e.g., "podcast" → Lenny's Podcast).

2. **Retrieve + Generate**:
   - Query → Retrieve top-k chunks.
   - Prompt: "Use only this context: {chunks}. Answer: {query}".
   - Iterate: Eval retrieval relevance/breadth/depth.

3. **Test/Optimize**:
   - Metrics: Relevance, hallucination rate, answer quality (human/AI prefs).
   - See [rag-examples.md](references/rag-examples.md) (chunking, podcast doc case).

Example: For podcast transcripts, chunk by topic; generate hypotheticals like "What frustrates Chip about AI hype?"

## Evals Design Workflow

Evals guide development/uncover opportunities. Pragmatic: 5-10 for core paths at scale; vibes for peripherals.

1. **Scope**: Core user paths/failure modes (e.g., research agent: search queries → results → summary).
2. **Design**:
   - Prompts + gold answers (expert-written).
   - Metrics per step: Relevance (cosine/LLM judge), breadth/depth (diversity/overlap), verifiability (exact match).
   - Coverage: Segment users, edge cases.
3. **Run/Iterate**:
   - Baseline model/app.
   - A/B changes (prompts/data).
   - Threshold: Good enough (80%+)? Ship; else fix.

When to skip: Low-risk/non-competitive; traffic validates.

Template (adapt):
```
Eval: {Task} (e.g., Research Summary)
Prompts: [{list 20-50}]
Metrics: {relevance@K, hallucination, completeness}
Gold: {expected outputs}
```

See [evals-patterns.md](references/evals-patterns.md) (research agent, verbosity).

## Productivity & AI Tool Impact Measurement

Hard to measure; use proxies/trials.

1. **Quick questions**:
   - Manager: "AI subs or +1 headcount?"
   - Exec: Business metrics driven?
2. **Randomized trial** (e.g., Cursor):
   - Buckets: High/mid/low performers.
   - Split: 50% get tool.
   - Track: PRs/velocity/output quality (code review pass rate).
3. **Caveats**: Varies by seniority (seniors boost most? Or resist?); holistic system thinking > raw output.

Example: 30-eng team trial showed high-performers gained most.

## Idea Generation & AI Strategy

Idea crisis? Build from frustrations.

1. **Workflow**:
   - Week: Log frustrations ("Google Docs image export sucks").
   - Brainstorm: "AI fix? Micro-tool via v0/Cursor."
   - Validate: User talk + quick prototype.
2. **Strategy**:
   - Mix top-down (killer use cases) + bottom-up (hackathons).
   - Upskill: Subscriptions + workshops.
   - Org: Blur eng/prod (evals ownership); seniors architect/review, juniors/AI generate.
   - Adoption: Internal (knowledge bots), customer-facing (booking/support, measurable conversion).

Future: Post-training/multimodal gains; test-time compute.

## When to Load References
- New RAG/evals: Read examples/patterns.
- Audit: hype-table.
- Always reference transcript insights for rationale.

Output: Actionable plans/checklists/prototypes. Iterate via user feedback.

```
skill-name/
├── SKILL.md
└── references/
    ├── hype-table.md
    ├── concepts.md
    ├── rag-examples.md
    ├── evals-patterns.md
```
