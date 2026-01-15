---
name: ai-evals-builder
description: Systematic workflow for error analysis and building evals to measure and improve LLM/AI applications (agents, assistants). Use when users provide traces/logs from LLM apps and want to: (1) Identify failure modes via open/axial coding, (2) Prioritize issues by frequency, (3) Create code-based or binary LLM-as-judge evals, (4) Validate judges against human labels, (5) Set up monitoring/unit tests. Grounded in real examples like property management agents with tools/RAG/multi-channel. Handles subjective quality (handoffs, flow, hallucinations) beyond unit tests.
---

# AI Evals Builder

Transform Claude into an evals expert for LLM apps. Follow this data-driven workflow from Hamel Husain & Shreya Shankar: start with traces (logs/traces from observability tools), never skip error analysis. Goal: Actionable product improvements, not perfect evals.

## When to Use
- User shares traces/logs (e.g., Braintrust/Phoenix/LangSmith exports) or describes AI app issues.
- Queries like: "Debug my agent", "Eval this LLM output", "Find failures in my traces", "Build evals for handoffs".
- Prioritize top failures; build 4-7 evals max per app.
- Output: Prioritized issues, eval prompts/scripts, validation matrices, monitoring setup.

## Core Workflow (Follow Sequentially)

### 1. Gather & Sample Traces
- Use observability: Braintrust, Phoenix, Arize, LangSmith (export CSV/JSON with full traces: prompt, inputs, tool calls, outputs).
- Sample 100+ recent production traces (or until **theoretical saturation**: no new failure types).
- Focus: Multi-turn convos, edge cases (new users, garbled input).

**Action**: Ask user for 20-100 anonymized traces. If none, simulate from description.

### 2. Open Coding (Manual Error Analysis)
Appoint **benevolent dictator**: Domain expert (PM/user proxy) reviews traces.
- For each trace: Note **first upstream error** (e.g., "Should handoff to human", "Hallucinated virtual tour", "Janky text flow").
- Be detailed/specific (avoid "janky"); product hat on: "Is this good UX/business outcome?"
- Time: 20-100 traces (addictive; learn fast).

**Example** (Nurture Boss property agent):
| Trace Summary | Open Code |
|---------------|-----------|
| User asks 1BR+study; AI says none, ends convo | Should have handed off to human |
| Garbled SMS: "I've been texting you all day. Please." | Conversational flow janky due to SMS splitting |
| AI offers virtual tour (none exists) | Hallucinated virtual tour feature |
| Abrupt tool call: transfer_call without confirm | Did not confirm call transfer with user |

**Action**: Review user traces; output table of open codes. Iterate if needed.

### 3. Axial Coding (Categorize with LLM)
Export open codes to CSV. Use LLM to group into **axial codes** (actionable failure modes).

**Core Prompt** (paste into Claude/GPT/Sheets=AI):
```
Analyze these open codes from LLM traces. Create 5-10 axial codes: actionable failure categories (e.g., "human handoff issues", "tour scheduling errors"). Group each open code to one axial code. Output: CSV with columns: open_code, axial_code, count_frequency.

Open codes: [paste list]
```

**Refine**: Review LLM output; make specific/actionable (e.g., "capability limitations" → "follow-up promises not kept").

**Nurture Boss Example Axial Codes**:
- Human handoff/transfer issues (17%)
- Conversational flow (text/SMS)
- Misrepresentation/hallucinations
- Tour scheduling/rescheduling
- Formatting/output errors

**Action**: Generate/refine axial codes for user data.

See [references/axial-coding-prompt.md](references/axial-coding-prompt.md) for full prompt variants.

### 4. Prioritize (Count & Pivot)
- Re-label all open codes to refined axial codes (LLM prompt: "Categorize note into: [list axial codes] or 'none'").
- Pivot table (Google Sheets/Excel): Count frequencies.
- Drill-down: Double-click top issues for sub-traces.

**Prioritization**: Fix obvious (prompts/eng bugs) first. Eval pesky/subjective ones (e.g., handoffs).

**Action**: Build/share pivot table screenshot/CSV.

### 5. Build Evals
For top issues:
- **Code-based** (cheap/simple): Python checks (e.g., JSON valid? Length <X? No banned phrases?).
- **LLM-as-Judge** (subjective): Binary pass/fail prompt. Scope: ONE failure mode.

**LLM Judge Template** (Handoff example):
```
Judge if this trace has a human handoff error. Output JSON: {"handoff_error": true/false}

Rules (when handoff REQUIRED):
- Explicit user request ignored.
- Policy: sensitive issues, same-day tours, tool unavailability.
- Loop/unclear resolution.

Trace: [full trace]

Reason briefly, then JSON.
```

Adapt rules from axial codes/PRD.

**Action**: Generate custom judge prompt/script for user's top failure.

See [references/llm-judge-template.md](references/llm-judge-template.md).

### 6. Validate Judge (Align to Human)
- Label 50+ traces manually (your open codes as gold standard).
- Run judge; build **confusion matrix**:
```
          Judge True | Judge False
Human True | TP      | FN
Human False| FP      | TN
```
- Metrics: Precision/Recall on errors (avoid naive accuracy; rare errors mislead).
- Iterate prompt if FP/FN >5-10%.

**Example Matrix** (Handoff):
|          | Judge Error | Judge Pass |
|----------|-------------|------------|
| **Human Error** | 12 | 2 |
| **Human Pass**  | 1  | 35 |

**Action**: Request gold labels; compute matrix; iterate.

See [references/validation-matrix.md](references/validation-matrix.md).

### 7. Deploy & Iterate
- **Unit tests**: Hardcode failing traces; run judge in CI.
- **Monitoring**: Cron/sample prod traces daily; dashboard failure rates.
- Flywheel: Fix → Re-run evals → Monitor → Repeat.
- Cost-optimize: Mini models for judges.

## Best Practices
- **Binary only**: No 1-5 scales (unreliable).
- **Human-first**: No auto-evals initially; LLM for synthesis post-open coding.
- **Data > Hypotheticals**: Always ground in traces.
- Misconceptions: Evals ≠ unit tests (full spectrum); AI can't replace domain expert; do once upfront, maintain 30min/week.
- Tools: Sheets for pivots/prompts; build custom trace viewer (AI-assisted).

## Next Steps
After analysis: Suggest fixes (e.g., "Add handoff rules to system prompt"). Ask for more traces to iterate.

For complex: Recommend course (Maven: AI Evals).
