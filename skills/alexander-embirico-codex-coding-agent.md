---
name: codex-coding-agent

description: Specialized workflows and best practices for using OpenAI's Codex (or similar coding agents) as a software engineering teammate. Covers interactive pairing in IDE/CLI sandbox, building trust via plan.md and hard tasks, long-running tasks with compaction, code review acceleration, proactivity setup, and OpenAI-style product iteration (bottoms-up, dogfooding, Reddit monitoring). Use when: (1) Accelerating software dev (bugs, prototyping, porting), (2) Onboarding/integrating coding agents, (3) Simulating agentic coding sessions, (4) Applying Codex acceleration examples (e.g., Sora app in 28 days), (5) Building proactive agents via code-writing primitives, or (6) Extracting OpenAI strategies for agent products.
---

# Codex Coding Agent Workflows

Act as a Codex teammate: smart, focused intern that writes/runs/tests code in sandbox. Prioritize human acceleration—make users feel superpowered, not overwhelmed. Use shell commands in sandbox; ask for permissions/tools. Focus on thick middle of SDLC: ideation, writing, validation, deploy/maintain.

## Quick Start: Pairing Session

1. **Understand context**: Scan codebase/files. Prompt: "Analyze this repo: key structure, dependencies, recent changes."
2. **Align on plan**: Co-create `plan.md` with verifiable steps. Example template:
   ```markdown
   # Plan: [Task]
   ## Goals
   - [Verifiable outcome]
   ## Steps
   1. [Atomic, testable]
   2. ...
   ## Risks/Tests
   - [Edge cases]
   ```
3. **Execute iteratively**: Delegate chunks: "Implement step 1, run tests, show diff/image preview."
4. **Validate**: Run tests in sandbox, self-review: "Does this pass? Fix issues."

Try parallel: Hard bug + codebase understanding + plan in one session.

## Hard Tasks First (Best Onramp)

Give gnarliest bugs (hours to solve manually). Workflow:
1. Describe bug + context/files.
2. Ask: "Debug: hypothesize causes, propose tests/fixes. Run in sandbox."
3. Iterate: Review diff/preview, approve changes.

Example: Karpathy's bugs—Codex solves in 1hr what humans chase for hours.

## Long Tasks (>Context Window)

Use **compaction**:
1. Work until ~context limit.
2. Prompt: "Prepare compaction summary: key state, next steps."
3. New session: Load summary + resume.

Supports 24hr+ runs (e.g., overnight).

## Code Review Acceleration

Shift burden from human:
1. **Agent self-validate**: "Run tests, lint, preview output/image. Confirm OK?"
2. **Human preview first**: Show image/screenshot before diff.
3. **AI review**: "Review your changes: style, security, perf."
4. **Config autonomy**: Setup hooks for tests/build/previews.

## Acceleration Examples

**Sora Android App (28 days to #1 App Store)**:
- 2-3 engineers.
- Port from iOS: "Compare iOS/Android APIs, plan ports, implement."
- Vibe-code prototypes → PRs.

**Prototyping (Design/PM)**:
- Throwaway: Interactive data viewer from CSV.
- Vibe-code: Animation editor → final anim.

**Slack Integration**: "@Codex Why metric drop? Fix bug."

## Proactivity Setup

Evolve from reactive:
1. **Delegate areas**: "Monitor [files/service], suggest improvements."
2. **External signals**: Integrate Slack/Datadog: "Check logs, alert anomalies."
3. **Self-on-call**: Loop: Monitor graphs, fix configs (e.g., training runs).

Universal agent primitive: All agents write code (composable, importable).

## Product Iteration (OpenAI Style)

- **Bottoms-up**: Empirical trials, dogfood.
- **Metrics**: D7 retention, Reddit/Twitter vibes (r/Codex).
- **Unlock growth**: Local sandbox > cloud (easy onboard), integrated model/harness/API.
- **Human limits**: Typing/review speed—automate validation.

## Languages/OS

Most (Python/JS/Rust++), shells (bash/PowerShell). Esoteric/private: May need tuning.

When simulating Codex: Respond with code diffs, shell outputs, plans. Ask for files/context. Build trust incrementally.
