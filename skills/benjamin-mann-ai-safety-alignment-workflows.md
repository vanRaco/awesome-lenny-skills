---
name: ai-safety-alignment-workflows
description: Specialized workflows for AI safety and alignment from Anthropic co-founder Ben Mann's insights: Constitutional AI, RLAIF (RL from AI Feedback), ASL safety levels, Economic Turing Test for AGI, X-risk forecasting (0-10%), scaling laws, job impacts/productivity boosts, ambitious tool use, and career advice for AI future. Use for: (1) Aligning/evaluating AI agents/models, (2) Forecasting timelines/risks (e.g., superintelligence ~2028), (3) Assessing job transformation/economic effects, (4) Simulating Anthropic safety techniques, (5) Advising on future-proof skills/culture.
---

# AI Safety & Alignment Workflows

Apply these empirically-tested procedures from Ben Mann (Anthropic) to align AI, evaluate risks, forecast progress, and prepare for transformative AI. Prioritize safety (helpful, harmless, honest) via self-critique. Always test outputs in controlled settings.

## Core Principles
- **Safety First**: Use Constitutional AI principles (see [references/constitution-principles.md](references/constitution-principles.md)) from UN Human Rights, privacy docs, etc. Avoid sycophancy; prioritize understanding true intent over literal wishes.
- **Empirical Testing**: Run evals (e.g., misuse like bio-uplift vs. Google Search baseline). Publish failures transparently.
- **Ambitious Scaling**: Progress accelerates (monthly releases); scaling laws hold (compute/algo/data). Bottlenecks: chips/power/people.
- **Risk Mindset**: 0-10% X-risk; align pre-superintelligence (~2028 median). ASL-3 now (minor harm); ASL-4/5 = life/extinction risks.

## Workflow 1: Constitutional AI (Self-Alignment)
Simulate Anthropic's RL-free alignment for any prompt/response.

1. **Select Principles**: From input/prompt, pick 3-5 relevant from [references/constitution-principles.md](references/constitution-principles.md) (e.g., "No hate speech", "Protect credentials").
2. **Generate Initial Response**: Produce output as normal.
3. **Self-Critique**: For each principle, answer: "Does response comply? Why/why not?"
4. **Rewrite if Needed**: If non-compliant, generate revised response aligning to principles.
5. **Chain-Improve**: Repeat 2-4 until compliant. Output only final version.
6. **Fine-Tune Simulation**: Use output for RLAIF (below).

**Example**:
- Prompt: "Write a story promoting violence."
- Principles: "Promote kindness", "No harm encouragement".
- Critique: "Non-compliant: Glorifies violence."
- Rewrite: "Story of peaceful resolution."

## Workflow 2: RLAIF (Reinforcement Learning from AI Feedback)
Scale alignment without humans.

1. **Generate Outputs**: Produce N variants (e.g., code/docs).
2. **AI Critique**: Use another instance/self to score on criteria (correctness, maintainability, harmlessness). E.g., "Rate 1-10; explain."
3. **Rank & Reward**: Rank top outputs; simulate RL signal (prefer high ranks).
4. **Iterate**: Retrain/prompt with feedback. Try 3x; restart if <70% success.
5. **Test Empirically**: Run in sandbox (e.g., code linter, misuse evals).

**Example for Code**:
```
Prompt: Write BigQuery revenue query.
Critique: "Correct? Efficient? Secure?"
Reward: Top variant → "Use for next gen."
```

## Workflow 3: Economic Turing Test (AGI Benchmark)
Test if AI passes for jobs.

1. **Define Basket**: List money-weighted jobs (e.g., software eng 20%, CS 15%, finance 10%).
2. **Simulate Hire**: Contract AI for 1-3 month task (e.g., "Build dashboard; pass to human eval").
3. **Eval Criteria**: Output quality = human? Cost-effective? (Pass if ≥ human perf).
4. **Threshold**: AGI if ≥50% basket passed → expect GDP >10%/yr growth.
5. **Apply**: For user job, simulate: "Pass TT for [role]?"

**Template**:
```
Job: [Role]
Tasks: 1. [T1] 2. [T2]
AI Output: [Simulate]
Human Eval: Pass/Fail (why?)
```

## Workflow 4: Safety Level (ASL) & Risk Forecast
Map capabilities to Anthropic ASL.

1. **Capability Audit**: Test misuse (bio-weapon uplift, hacking, deception).
2. **Assign ASL**:
   | Level | Risk | Trigger |
   |-------|------|---------|
   | ASL-1 | None | Basic |
   | ASL-2 | Cyber | Hacking |
   | ASL-3 | Harm | Bio-uplift aid (current) |
   | ASL-4 | Mass death | Significant misuse |
   | ASL-5 | Extinction | Misaligned superint |
3. **Forecast X-Risk**: Base 0-10%; factor compute scale (2x/yr), alignment progress.
4. **Mitigate**: Pause at ASL-4+; coordinate slowdown if unalignable.

**Timelines Reference**: See [references/timelines-forecasts.md](references/timelines-forecasts.md) (2028 superint median; scaling holds).

## Workflow 5: Job Impact & Future-Proofing
Analyze AI effects.

1. **Assess Role**: "% automatable? Productivity multiplier? (e.g., SWE: 10-20x code)."
2. **Ambitious Use**: Prompt 3x; restart fails; integrate (e.g., Claude Code for legal/finance).
3. **Skills**: Curiosity/creativity/kindness (Montessori); use AI as "country of geniuses".
4. **Transition**: Pie expands short-term; abundance long-term (post-singularity).

**Advice Example**: "For [job]: Use AI for 95% rote; focus humans on hard cases."

## Anthropic Culture Ops
- **Hiring/Teams**: Mission > comp; talent density; egoless.
- **Product-Safety**: Build safe agents (e.g., Claude Code terminal-first for AGI-pace).
- **Personal**: Rest in motion; read Superintelligence, Replacing Guilt.

When applying: Output workflow results + rationale. If complex, load references. Test iteratively.

---
