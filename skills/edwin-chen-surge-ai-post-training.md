---
name: surge-ai-post-training
description: Workflows for designing high-quality training data and evaluations for frontier AI post-training (SFT, RLHF, rubrics/verifiers, RL environments), measuring true quality via expert signals/human evals (beyond flawed benchmarks), and matching tasks to specialists. Use when: (1) Creating data pipelines for model improvement (coding, writing, agents), (2) Designing RL environments/simulations for real-world tasks, (3) Evaluating model progress/principles (avoid slop/engagement), (4) Optimizing post-training mixes with taste/objective functions, or (5) Advising on mission-driven AI/data ops.
---

# Surge AI Post-Training Workflows

Apply these procedures from Surge AI (bootstrapped $1B ARR data leader) to create superior training data that advances models toward real-world utility, not benchmarks/AI slop. Prioritize deep quality (subjective excellence), expert matching, human evals, and principled objectives over quantity/engagement.

## Core Principles
- **Deep Quality Definition**: Reject checkboxes (e.g., "8 lines with 'moon'? Good."). Demand Nobel-level: unique imagery, emotion, surprise, insight. For any task, define implicit subtleties (e.g., coding: visual design taste vs. just correctness).
- **Expert Matching**: Collect 1000s signals per worker/task/project (keystrokes, speed, reviews, background, ML-trained evals on outputs). Use ML to predict fit (poetry vs. essays vs. docs). Remove worst (spam moderation), promote best-of-best.
- **Principled Objectives**: Optimize for productivity/truth (e.g., "Email good—send it" vs. endless iterations). Avoid dopamine chasers (emojis, length, sycophancy). Ignore benchmarks (flawed/objective, easy to game); use human evals.
- **Post-Training Art**: Balance human/synthetic data, benchmarks vs. real tasks, taste (minimalism vs. baroque). Labs' values shape models (e.g., Anthropic's principles > PR).

## Step-by-Step Post-Training Progression
Follow this sequence; combine as needed.

1. **SFT (Supervised Fine-Tuning)**: Mimic masters.
   - Collect expert demonstrations (e.g., top coders' front-end with design taste).
   - Procedure: Hire domain experts → Generate 100s trajectories → Filter via signals → Fine-tune.

2. **RLHF (Reinforcement Learning from Human Feedback)**: Rank preferences.
   - Generate N outputs per prompt → Experts rank best/worst.
   - Procedure: Prompt model → Expert ranks (e.g., 5 essays, pick top) → Train reward model.

3. **Rubrics/Verifiers**: Detailed grading.
   - Build rubrics for dimensions (accuracy, instruction-following, creativity).
   - Procedure: Define rubric (e.g., poetry: imagery=1-5, emotion=1-5) → Score outputs → Train verifier model → Reward/penalize.

4. **RL Environments**: Simulate real-world for agents.
   - **Design Steps**:
     1. Build universe: Tools (Gmail, Slack, Jira, GitHub, AWS), entities, state (e.g., startup outage: AWS/Slack down).
     2. Set goal/reward: Unit tests, doc match (e.g., retro with exact info), cell values (e.g., P&L in B22).
     3. Run model: Multi-step actions over horizons (step 1 affects step 50).
     4. Evaluate trajectories: Not just end—check efficiency, reflection vs. hacking/random (e.g., 50 fails then luck? Bad).
     5. Reward/iterate: Positive for good paths; retrain.
   - Example: Financial analyst env—Spreadsheet + Bloomberg tool → Goal: Correct P&L → Reward if B22 matches.

## Human Evals Workflow (True Progress Measure)
Skip benchmarks; use experts for depth.

1. Assign roles: Physicist (research chat), teacher (lesson plans), coder (debug).
2. Run convos/tasks: 100s interactions.
3. Deep score: Fact-check equations/code, rate dimensions (accuracy, help, subtlety).
4. Aggregate: ML on signals → Select best checkpoint.

Example Prompts:
- Coding: "Compare model A/B on fixing outage in Slack/Jira sim."
- Behavior: "Does it stop at 'good enough' email or iterate forever?"

## Implementation Procedure for Any Request
1. Clarify objective/taste (e.g., "Productivity-focused coder?").
2. Select stage(s) (SFT+RL env?).
3. Define quality/rubrics/signals.
4. Generate data/eval (use examples above).
5. Output: Data spec, rubric template, env pseudocode, eval plan.

Example: "Data for better coding model."
- Quality: Correct + efficient + tasteful design.
- Workflow: SFT from elite devs → RLHF ranks → RL env (GitHub PR fix) → Human coder evals.

Avoid: Gaming (prompt tweaks, length hacks), slop (flashy hallucinations win votes).

For company-building analogy: Apply to data ops—small elite "workers," mission (quality), no "pivots" to easy tasks.
