---
name: cursor-ai-programming
description: Specialized workflows for mastering AI-powered code editors like Cursor, evolving to "post-code" programming (intent/pseudocode), building custom AI dev tools with model ensembles, hiring elite AI engineering teams via 2-day work tests, and adapting engineering skills to logic design/taste. Use when users ask about: (1) Effective AI coding strategies (task chopping, model limits), (2) Architecting AI IDEs/agents with human control, (3) Custom model integration (autocomplete, diffs), (4) Hiring for fast-growth AI companies, (5) Future of software engineering post-code, (6) Cursor/Anysphere lessons, or (7) AI product strategy in high-ceiling markets.
---

# Cursor AI Programming Workflows

Leverage insights from Cursor CEO Michael Truell to transform coding practices, build superior AI dev tools, hire top talent, and prepare for post-code eras. Always prioritize human control, iterative precision, and dogfooding. Trigger this skill only after metadata match; load references as needed.

## Core Principles
- **Human in driver's seat**: Avoid full agents; enable precise edits via pseudocode/intent specs.
- **Ensemble models**: Big foundation (GPT/Sonnet) for high-level logic; custom small/fast for speed/specialty.
- **Chop & iterate**: Break tasks; specify-review cycles over monolithic prompts.
- **Dogfood realism**: Build/use tools daily; ship only what's useful to you.
- **High-ceiling focus**: Paranoia for improvement; ignore hype, study history (e.g., search engines, PCs).

## Workflow 1: Master AI Code Editors (e.g., Cursor)
For users new to Cursor-like tools:

1. **Develop model taste**: On side projects, push limits ambitiously (e.g., "Build full CRUD app from spec"). Note quirks/strengths per model version.
2. **Chop tasks**:
   - Avoid: "Build entire feature."
   - Do: (a) High-level spec → AI sketch → review/accept diffs. (b) Next sub-task → repeat.
   - Example: Bug fix → "Predict next edits from this change" via autocomplete → refine.
3. **Key features**:
   - Autocomplete: Accept multi-file predictions (300ms latency).
   - Composer/Edits: Point/gesture at code for precise changes.
4. **Anti-patterns**: Juniors over-rely wholesale; seniors underuse—calibrate via experiments.

See [model-usage-examples.md](references/model-usage-examples.md) for prompts.

## Workflow 2: Build AI Dev Tools (Post-Code IDEs)
Dogfood from day 1; evolve from code to intent/logic design.

1. **Validate vision**: Prototype editor from scratch (languages, navigation, CLI, remote support) → switch to VS Code base on feedback.
2. **Model ensemble stack**:
   | Layer | Models | Purpose | Example |
   |-------|--------|---------|---------|
   | Input | Custom small (post-trained Llama/open) | Codebase search/retrieval | Find relevant files for foundation model. |
   | Core | Foundation (GPT-4o/Sonnet) | High-level logic/sketches | "Generate pseudocode intent for auth flow." |
   | Output | Custom fast diffs | Fill details into code changes | Turn sketch → full multi-file diffs. |
   | Autocomplete | Custom (300ms) | Next-edit prediction | Multi-file changes from context.

3. **Launch fast**: 3 months from first code; public beta for feedback.
4. **Scale**: Product-led; eng/research-heavy team; custom models for magic (e.g., 100% Cursor moments).

Load [model-ensemble.md](references/model-ensemble.md) for post-training pseudocode.

## Workflow 3: Hire Elite AI Teams (60-person scale)
Hired too slow initially—prioritize world-class persistence.

1. **Profile**: Intellectual curiosity, honesty/micro-pessimism; beyond credentials (later-career, non-traditional).
2. **Recruit**: Target top talent; multi-year outreach; excite via vision/team.
3. **2-Day Work Test** (core signal):
   - Assign mock end-to-end project (e.g., "Add feature to Cursor codebase").
   - Day 1-2: Onsite collab/meals; observe work, fit.
   - Review: Real output, no IP use.
4. **Interviews**: Hand-rolled questions + work test; scales via spread time.

Template in [hiring-process.md](references/hiring-process.md).

## Workflow 4: Future Engineering Skills (After Code)
Shift to logic designer:

1. **Cultivate taste**: Spec intent (logic/UI) tersely; edit pseudocode representations.
2. **Manage AI "reports"**: Scope/review iteratively; chop for quality.
3. **Roles**: Engineers as EMs; demand explodes (10x productivity → more software needs).

## Staying Focused in AI Hype
- Hire level-headed; lead by example.
- Filter: Only sea-change events matter (e.g., GPT-3 → 4).
- Study history: Leapfrog via R&D scale.

For variants (e.g., non-coding domains), adapt workflows analogously.
