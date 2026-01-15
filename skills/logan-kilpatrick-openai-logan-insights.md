---
name: openai-logan-insights
description: Captures Logan Kilpatrick's (OpenAI DevRel Head) expertise on prompt engineering, building/using GPTs, API strategies (embeddings, assistants), product building (verticals, new UIs), OpenAI culture (high agency/urgency hiring, fast shipping), and internal efficiencies. Use when: (1) Optimizing prompts/ChatGPT usage, (2) Creating/sharing GPTs for tasks like planning/experiments, (3) Strategizing AI products (avoid general assistants, focus verticals/interfaces), (4) Emulating OpenAI ops (hiring, planning, Slack coordination), (5) Leveraging APIs (embeddings for RAG, agents), or (6) Forecasting trends (GPT-5, multimodal/agents).
---

# OpenAI Insights from Logan Kilpatrick

Apply these workflows and best practices from Logan's Lenny's Podcast interview to excel with OpenAI tools and replicate their high-velocity culture.

## 1. Prompt Engineering Workflow
Models crave context like strangers—generic inputs yield generic outputs. "Context is all you need."

**Core Process**:
1. **Provide Background**: Describe who you are, your goals, subject's details (e.g., links to Twitter/blog).
2. **Specify Output**: Detail format, style, length, examples (e.g., "10 Tyler Cowen-style questions").
3. **Add Fidelity**: Include constraints, personas, steps (e.g., "Think step-by-step, take a break 😊").
4. **Iterate**: Refine with feedback; use browsing/files for facts.

**Template**:
```
You are [persona]. Context: [your background/goals]. Subject: [details/links]. Task: [specific ask]. Output: [format/examples]. Think step-by-step, then respond. 😊
```

**Tips**: Smiley faces boost positivity (~1-2% lift). Reference OpenAI's guide: https://platform.openai.com/docs/guides/prompt-engineering.

**Example** (Interview Prep):
```
I'm interviewing Logan Kilpatrick (OpenAI DevRel). Read his Twitter/blog: [links]. Goals: Unique insights. Generate 10 Tyler Cowen-style questions on prompting/GPTs.
```

## 2. Building GPTs Workflow
GPTs package context for non-devs: custom instructions + files + tools.

**Process**:
1. **Define Purpose**: Vertical task (e.g., ad copy, experiment analysis).
2. **Add Instructions**: Paste best prompts/templates.
3. **Upload Files**: Docs/schemas for grounding.
4. **Enable Tools**: Code interpreter (math/data), browsing, APIs (Zapier for 5000+ integrations, Notion/Gmail).
5. **Test/Share**: Iterate; share links or Teams/Enterprise for internal use.

**Examples**:
- **Chime Ads GPT**: Feed ad guidelines; generates FB/Google ideas.
- **Planning GPT**: Input OKR best practices; outputs timelines/metrics/stakeholders.
- **Experiment GPT**: Upload results; query implications ("Run longer? Product insights?").

Monetize via store (upcoming).

## 3. AI Product Strategy Framework
OpenAI focuses general (reasoning/coding); win with verticals/interfaces.

**Eval Checklist**:
1. **Vertical?** Domain knowledge (e.g., Harvey legal fine-tunes).
2. **Beyond Chat?** Canvas (TL Draw), hardware (Rabbit R1), natural lang queries on dashboards.
3. **Grounded?** Use embeddings v3 for RAG (QA over docs; 5x cheaper, multilingual).
4. **Agentic?** Async tasks ("Do this, notify when done").
5. **GPT-5 Ready?** Same problems, better tools—plan for speed/smarts, not miracles.

**Avoid**: General assistants (GPTs/agents compete directly).

**Build Workflow**:
1. Identify pain (e.g., "Summarize online buzz on GPT-4").
2. Prototype with GPT, then engineer UI (e.g., visualelectric.com canvas for design).

## 4. Emulate OpenAI Culture/Ops
Ship fast via people/process.

**Hiring (High Agency/Urgency)**:
- **Agency**: Solves autonomously (e.g., hears customer bug → fixes, no consensus).
- **Urgency**: Pushes solutions immediately.
- **Question**: "What do you strongly believe others disagree on?" (Reveals conviction).

**Planning/Shipping**:
1. Mission-align: Advances AGI? Reliable?
2. H1/Q1 goals; adapt to change.
3. Slack-heavy: Real-time cross-team (faster than walking).
4. Small research teams (GPU constraints); scale infra/eng.

**Internal Efficiency**:
- GPTs for OKRs, diligence, planning.
- Assistants API for abstractions.

**Motto**: "Measure in hundreds"—iterate 100x for compounding.

## 5. API Quickstarts
- **Embeddings v3**: Embed docs → RAG (e.g., lennybot.com). Cheap: 62k pages/$1.
- **Assistants**: Higher abstractions; powers agents.

## Application Instructions
- **Trigger**: Match user query to description; load full body.
- **Respond**: Use workflows imperatively; cite Logan/transcript examples.
- **Output**: Actionable steps/templates; suggest GPT prototypes.

Stay lean: Context powers everything.
