---
name: ai-evals-designer
description: Design high-quality AI evaluations (evals), rubrics, and reinforcement learning (RL) environments using workflows from top AI labs and expert labor marketplaces like Mercor. Use when users need to: (1) Create benchmarks or success criteria to measure/improve model capabilities in any domain (e.g., legal redlining, medical diagnosis, coding, creative writing); (2) Build evals for RLHF/RLAIF verifiers; (3) Test AI automation of enterprise value chains; (4) Generate post-training data or sales collateral demonstrating model strengths. Triggers: "Create eval for [task]", "Rubric for [capability]", "Measure AI performance on [domain]".
---

# AI Evals Designer

Evals are the PRD for models: Define success criteria to benchmark progress, reward RL trajectories, or demo capabilities. Focus on domains where humans outperform models (e.g., nuanced reasoning, tool use, long-horizon tasks). Prioritize scalable rubrics for RLAIF over one-off human feedback.

## Core Workflow: Create an Eval/Rubric

Follow this 5-step process for any task/domain. Output: Rubric + sample eval set + scoring instructions.

1. **Define the Task**: Specify input/output. E.g., "Given a contract and proposed changes, produce a redlined version identifying risks."
   - Identify failure modes: What do models miss? (E.g., subtle legal clauses.)

2. **Break into Criteria**: List 5-10 atomic components of excellence, weighted by importance (total 100 points).
   - Use expert lens: Simulate domain pro (lawyer, doctor).
   - Criteria types: Completeness (did it cover X?), Accuracy (correct?), Creativity (novel?), Efficiency (minimal errors?).

3. **Set Scoring Scale**: 0-10 per criterion or binary checklists. Add partial credit.
   - Avoid reward hacking: Make criteria verifiable, multi-faceted.
   - For RL: Generate model outputs -> Auto-score via rubric -> Reward high scores.

4. **Generate Eval Set**: Create 20-50 diverse examples.
   - Inputs: Edge cases, real-world variations.
   - Gold outputs: Ideal human examples (or simulate via expert simulation).
   - Use for benchmarking: % passing threshold.

5. **Validate & Iterate**: Test on models. Measure saturation (e.g., SWE-bench). Refine for data efficiency.

**Rubric Template**:
```
Task: [Describe]

Total Score: /100

Criterion | Weight | Description | Score (/10)
---|---|---|---
1. [e.g., Identifies all risks] | 20% | Must flag liability clauses | 
2. ... | ... | ... | 
Instructions: Partial credit for partial coverage. Examples: [Provide 2-3].
```

## Usage Patterns

- **Benchmarks**: Static test sets (e.g., Olympiad Math). Load references/[DOMAIN].md for starters.
- **RL Verifiers**: Dynamic rubrics for RLAIF. Generate N outputs per prompt -> Score -> Reward top.
- **Enterprise Value Chain**: Map company workflow (e.g., architecture firm diagrams). Eval end-to-end automation.
- **Marketing Collateral**: "Model scores 92% on [Eval Name] vs. prior 65%."

## Domain-Specific Guidance

Load only needed references:

- **Legal/Contracts**: See [references/legal-redlining.md](references/legal-redlining.md)
- **Coding/Software**: See [references/coding-swe.md](references/coding-swe.md)
- **Creative/Humor**: See [references/creative-writing.md](references/creative-writing.md)
- **Medical/Diagnosis**: Adapt from x-ray example; rubric on accuracy, explanation.

## Best Practices

- **Scalability**: Rubrics > manual labeling. 10x data-efficient for post-training.
- **Expert Simulation**: Channel pros (e.g., Goldman bankers for finance evals).
- **Elastic Domains**: Prioritize software, PM, consulting (unlimited demand post-AI).
- **Assessment**: Test humans/AI with tools (e.g., "Build site in 1hr using Claude").
- **Avoid Saturation**: Evolve evals as models improve (e.g., long-horizon startups).

When user specifies domain/task: Run workflow, output rubric + 5-sample eval set. Propose references if complex.

---
**Bundled References** (simulated; in real skill: separate files)

**references/legal-redlining.md**:
# Legal Redlining Eval

Task: Redline contract changes.

Criteria (100pts):
1. Risk Identification (30%): Flags liabilities, ambiguities.
2. Formatting (20%): Track changes standard.
3. Completeness (20%): All sections.
4. Language Precision (15%): Concise edits.
5. No Introductions (15%): No new risks.

Sample Input: Boilerplate NDA...
Gold Output: [Redlined version].
Scoring Ex: Misses IP clause = -10.

**references/coding-swe.md**:
# SWE-Bench Style

Task: Fix GitHub issue.

Criteria:
1. Passes unit tests (40%).
2. Minimal changes (20%).
3. Handles edge cases (20%).
4. Code style (10%).
5. Docs (10%).

Use unit tests as low-freedom verifier.

**references/creative-writing.md**:
# Humor/Creative

Task: Write funny script.

Criteria (subjective rubric):
1. Originality (25%).
2. Timing/Punchlines (25%).
3. Relevance (20%).
4. Engagement (15%).
5. Grammar/Flow (15%).

Hire pros (e.g., Lampoon) for gold data.
