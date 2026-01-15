---
name: ai-native-block-practices
description: Replicate Block's AI-native transformation: Deploy Goose AI agent for 8-10 hours/week productivity gains, measure ROI (20-25% manual hours saved), shift to functional orgs, autonomous overnight workflows, hiring with AI mindset. Use when advising on enterprise AI adoption, agentic coding, org redesign for tech/AI focus, productivity measurement, or future engineering practices like vibe coding to autonomy. Triggers: "Build AI agent like Goose", "AI productivity metrics", "AI-native org structure", "Autonomous eng workflows".
---

# AI-Native Practices from Block

Adopt Block's strategies to become AI-native: Goose for agentic automation, functional orgs via Conway's Law, validated productivity metrics, leader-led adoption. Focus on non-tech teams building tools, overnight autonomy, questioning assumptions before automating.

## Quick Start: Deploy Goose

1. Download Goose (open-source desktop app): GitHub block/goose (Mac/Windows/Linux/Electron CLI).
2. Configure models: Plug in Claude/OpenAI API keys or local Ollama/open-source.
3. Add MCPs: Wrap tools (Git, Slack, Snowflake) in Model Context Protocol for agent actions.
4. Test: Prompt "Watch Slack, build PRs proactively" or "Organize photos by category".

**Example prompt**: "From this Slack thread [paste], open Git PR implementing feature X."

## Core Workflows

### 1. Goose Agent Deployment & Usage
- **MCP Creation**: Wrap tools in MCP (Anthropic protocol). Goose auto-generates/bootsraps.
  - Steps:
    1. Identify tool (e.g., GitHub, Snowflake).
    2. Write MCP wrapper (few lines JS/Python exposing APIs).
    3. Goose uses for orchestration (e.g., SQL -> Python analysis -> PDF report).
  - See [references/mcp-examples.md](references/mcp-examples.md) for Git/Slack/SQL wrappers.
- **Autonomous Mode**: Enable screen/voice watch for proactive tasks (e.g., reschedule meetings, PR from convos).
- **Non-Tech Use**: Risk teams build self-service apps (weeks -> hours).
- **Gosling Extension**: Mobile UI tests via Android accessibility API.

**When to read [references/goose-setup.md](references/goose-setup.md)**: Custom installs, CLI usage, voice/screen.

### 2. Measure AI Productivity
Company-wide: 20-25% manual hours saved. Eng: 8-10 hrs/week (AI-forward teams).

- **Process**:
  1. Self-report hours saved/week.
  2. Validate: Track PRs/throughput/features via data science formula (e.g., features shipped / baseline * hours adjustment).
  3. Baseline: "Worst it will be" – ride LLM improvements.
- **Template** (adapt in sheet):
  | Team | Self-Reported Hrs/Week | PRs (pre/post) | Throughput % | Adjusted Savings |
  |------|-------------------------|----------------|--------------|------------------|
  | Eng A | 10 | 1.5x | 20% | 25% manual hrs  |

See [references/productivity-framework.md](references/productivity-framework.md) for full formula/examples.

### 3. Org Transformation to Functional
Shift from GM silos to functional (single eng/design leads) for AI/tech depth (like Apple/Jobs).

- **Checklist**:
  1. Unify reporting: All eng to one leader.
  2. Hack weeks/special projects (2-5 engs, 8-9 projects).
  3. Top ICs collaborate; share policies/tools.
  4. Apply Conway's Law: Org ships what it is.
- **AI Boost**: Enables shared platforms, depth in legacy/greenfield.

### 4. Adoption Playbook
- Leaders use daily (Jack/Dhanji prompt Goose for personal tasks).
- Start small: Hack weeks (e.g., Goose, Cash App, Bitcoin).
- Non-tech first: Compress roadmaps (e.g., risk system).
- Interviews: Vibe coding tests, learning mindset > AI expertise.
  - Prompt: "Use Goose/Cursor to build X."
- Question assumptions: "Do we need tool/process?" before AI/build.

### 5. Future Engineering Workflows
- **Vibe to Autonomy**: From ping-pong (5-7 min sessions) to hours/overnight.
  - Prompt: "Build 5 experiments overnight from spec; discard 4."
- **Rewrite Ethos**: RM -RF app per release; bake incremental improvements into spec.
- **Parallel Experiments**: Describe multiples; AI builds while humans sleep.

**Example Spec**: "Rewrite app with new UI, respect race conditions/arch from [docs]; run A/B variants."

## Guidelines
- Open source everything (Goose success via contribs).
- Structure > Tools: Delete tests/offload > AI optimize.
- Code quality irrelevant: Focus user problem (YouTube ex.).
- Non-tech/juniors/seniors benefit most.

For variants/large codebases: See [references/legacy-adaptation.md](references/legacy-adaptation.md).

---
*References created from podcast: Load only as needed (e.g., MCP for tool X).*

<references>
**goose-setup.md**
# Goose Setup
1. `git clone https://github.com/block/goose`
2. `npm install` (Electron).
3. Config: `~/.goose/config.json` – models, API keys.
CLI: `goose "task"`.
Voice/Screen: Enable in settings; MCP for desktop control (AppleScript).

**mcp-examples.md**
# MCP Wrappers
GitHub MCP:
```js
// Expose PR/create
function createPR(repo, branch, title) { ... }
```
Slack: Watch channels, extract features.
Snowflake: SQL gen/execute.

**productivity-framework.md**
# Metrics Framework
Formula: Savings = (Self-report * 0.7) + (PR throughput delta * 0.2) + (Feature velocity * 0.1).
Ex: Goose cut tests 50%; structure saved 2-3x more.

**legacy-adaptation.md**
# Legacy Codebases
Greenfield: High gains. Legacy: Background AI (CI vuln patches, bug fixes overnight).
</references>
