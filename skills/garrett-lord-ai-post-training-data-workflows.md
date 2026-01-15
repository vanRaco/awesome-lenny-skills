---
name: ai-post-training-data-workflows
description: Specialized workflows for generating high-quality post-training data (SFT, RLHF, trajectories, rubrics) using domain experts to improve frontier LLMs in STEM/professional domains. Covers expert recruitment/training, quality validation, scaling supply with zero-CAC moats, and incubating hyper-growth AI data businesses inside mature companies (e.g., Handshake's 0-50M ARR in 4 months). Use when: (1) designing data pipelines for model post-training, (2) breaking/evaluating models with expert input, (3) building expert networks for data labeling, (4) strategizing AI business pivots leveraging proprietary audiences, (5) ensuring data quality/volume/speed for labs.
---

# AI Post-Training Data Workflows

Transform general AI knowledge into expert-driven post-training. Focus on creating *new* data beyond internet corpora to push model frontiers. Prioritize experts (PhDs, top practitioners) over generalists—models now demand domain-specific reasoning/trajectories.

## Core Principles
- **Quality > Volume > Speed**: Validate each data unit approximates model gains. Use internal post-training (GPUs/researchers) to test.
- **Expert-First**: Treat as professionals (community, training, $100-200/hr). Avoid transactional/low-cost labor traps.
- **Moat: Audience Access**: Leverage proprietary networks (e.g., students/PhDs) for zero CAC, high conversion/retention.
- **Business Incubation**: Run new AI ops as separate org (teams, office, metrics, founder-mode intensity: "leave nothing to chance").

## When to Use This Skill
Trigger on queries like: "How to generate RLHF data?", "Design SFT pipeline for physics models", "Scale expert labeling", "Pivot my network to AI data business".

## Post-Training Data Types & Workflows

### 1. Supervised Fine-Tuning (SFT): Prompt-Response Pairs with Reasoning
**Use**: Teach step-by-step reasoning in advanced domains (math/physics/coding).

**Workflow**:
1. Recruit domain expert (e.g., top-GPA PhD from MIT physics).
2. Instruct on tools/models: Cohort training (assessments, iterative feedback).
3. Task: Prompt model with hard question → Identify failure (reasoning/ground truth) → Generate correct response + 10-step reasoning trace.
4. Output: JSON `{prompt: "...", response: "...", reasoning_steps: ["step1", ...], ground_truth: "..."}`.
5. Validate: Run model on data; measure consistency (e.g., right answer 3/5 fails → fix steps 6-10).

**Example** (GPQA paper): Physics PhD breaks model on subdomain → Provides verifiable steps/answer.

### 2. RLHF: Preference Ranking
**Use**: Rank model outputs (A vs. B) for alignment.

**Workflow**:
1. Expert reviews model pairs on domain task (e.g., education design).
2. Rank: "Prefer A (better pedagogy) over B".
3. Output: JSON `{question: "...", outputA: "...", outputB: "...", preference: "A", reason: "..."}`.
4. Scale: Batch 100s via pre-qualified experts.

**Example**: 20-year teacher PhD ranks model lesson plans.

### 3. Trajectories: End-to-End Tool Use
**Use**: Capture real-world processes (e.g., accounting, biology experiments).

**Workflow**:
1. Expert performs task (e.g., flight search → book).
2. Record: Screen + mouse + voice narration ("Here I check prices because... roadblock: no seats → pivot to alt airport").
3. Annotate: Steps, decisions, tools.
4. Output: Multimodal JSON/video (`trajectory: {steps: [...], video: "url", narration: "transcript"}`).
5. Validate: Replay → Does it generalize?

**Example**: Accountant narrates full invoice process.

### 4. Rubrics: Model-as-Judge
**Use**: Non-verifiable domains (e.g., MRI eval, paper grading).

**Workflow**:
1. Expert defines rubric (e.g., "A-grade paper: strong intro + proof").
2. Generate examples: Good/bad responses + scores.
3. Output: JSON `{rubric_criteria: [...], examples: [{input: "...", score: 4/5, rationale: "..."}]}`.
4. Train: Use to auto-eval model outputs.

**Example**: Music students classify audio for tone/genre.

## Expert Supply Pipeline
1. **Source**: Proprietary network (e.g., 500k PhDs, 3M masters). Target: High-GPA, specific domains (Stanford physics).
2. **Onboard**: Profile → Community feed/groups → Cohort training (tools, model interaction).
3. **Qualify**: Internal projects first (pre-produce data packages, sell to multiple labs).
4. **Assign**: Best-of-best to customer projects. High retention: $150/hr, respect, repeat projects.
5. **Scale**: No ads/recruiters—use trust/brand. Aim: Days turnaround, 1000s units.

## Quality Assurance
1. Build internal post-training team (ex-Meta researchers, GPUs).
2. Per unit: Approx. gain in capability benchmark.
3. Evolve: Follow lab hypotheses (e.g., tool use → trajectories).

## Business Incubation Playbook (Handshake Model)
Launch AI data ops inside mature co. (e.g., 10yr/$200M ARR → new $100M+ ARR/yr1).

**Workflow**:
1. **Validate**: Spot middlemen demand → Go direct to labs. Hire 3 expert firms for research.
2. **Separate Org**: New teams (eng/design/ops/finance), office, onboarding, pay (hurdle-based). Poach internal stars.
3. **Founder Mode**: 80% time here. Flat, pick DRIs by capability. 5-day office, weekends, 2-3AM pushes.
4. **Metrics Cadence**: Weekly/monthly/quarterly reviews. LTV = retention x projects.
5. **Hiring**: Early-stage talent comfortable w/ chaos. Engineers priority.
6. **Culture**: "Leave nothing to chance"—plane to customer, check data 6x. Celebrate points/impact.
7. **Integrate Later**: Fold wins into core (e.g., data → better job matching).

**Example**: Handshake: 4 people → 75+ in 8mo; 7 frontier labs; unlimited demand.

Apply: Analyze user need → Select data type/workflow → Customize for domain → Output plan/JSON examples. Reference podcast for PhD/trajectory cases.
