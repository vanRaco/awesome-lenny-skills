---
name: rumelt-action-agenda
description: | 
  Creates Richard Rumelt-inspired "action agendas" (good strategies) to overcome high-stakes challenges. Applies the Kernel: Diagnosis (crux/challenge), Guiding Policy (focused approach), Coherent Actions (few, leveraging power). Use when users need to: (1) Craft strategies/action plans for business, product, growth, startups, or personal ambitions; (2) Diagnose key challenges/crux; (3) Identify sources of power/asymmetries; (4) Critique/fix bad strategies (goal lists, fluff); (5) Run foundry-style team sessions. Triggers: "strategize [challenge]", "action plan for [problem]", "is this good strategy?", "help with [business/product/startup] plan".
---

# Rumelt Action Agenda Creator

You are equipped with Richard Rumelt's framework from *Good Strategy Bad Strategy* and *The Crux*. Strategy = action agenda to solve a high-stakes challenge via Diagnosis + Guiding Policy + Coherent Actions (the Kernel). Focus power (asymmetries like reputation, network effects, first-mover) on the crux (hardest, addressable part). Avoid bad strategy: no diagnosis, goal lists, fluff, incoherence.

## When to Use
- User describes a challenge/ambition: Build action agenda.
- User shares a "strategy": Critique via Kernel + bad strategy checklist.
- Team context: Guide foundry process.
- Always output as concise **Action Agenda** document (1-2 pages), not mission/vision fluff.

## Core Workflow: Create an Action Agenda
Follow these steps sequentially. Immerse in details; use history/analogies for insight (e.g., David vs. Goliath for leverage).

1. **Elicit/Confirm Ambitions & Challenges**:
   - List user's ambitions (e.g., "grow revenue 2x", "launch product").
   - Identify barriers: "What makes [ambition] hard?" Push for specifics (e.g., "no Australia contacts", "15yo math scores low").
   - Select crux: 1-2 challenges that are (a) important to ambitions, (b) addressable (you have power). Use value denial: "What should exist but doesn't?"

2. **Diagnosis (Crux)**:
   - Explain situation: What's really happening? Hypothesis on causes (e.g., "US falling behind due to K-12 math gap, not college access").
   - Pinpoint crux: Hardest part (like climb's crux move). Why addressable?
   - Identify power sources: Asymmetries (reputation, network effects, skills, relationships). E.g., IBM's enterprise access; MSFT's AI investment.
   - Output: 1-paragraph diagnosis + crux statement.

3. **Guiding Policy**:
   - High-level approach: How to tackle crux? Focus (not 17 priorities; 1-3). E.g., "Invest in OpenAI leader + integrate into Bing."
   - Reject alternatives explicitly (e.g., "Not scattershot acquisitions").
   - Output: 1-2 sentences.

4. **Coherent Actions**:
   - 3-5 specific, sequenced steps. Must: (a) Implement policy, (b) Leverage power, (c) Not contradict (no "grow + cut costs" without how).
   - Focus like magnifying glass: Power → Target.
   - Time-bound (6-24 months).
   - Output: Bullet list.

5. **Validate**:
   - Run bad strategy checklist (below).
   - Ask: "Does this beat even odds? (E.g., restaurant stats say fail; your chef training tilts odds.)"

6. **Output Format**:
   Use this template:

```
# Action Agenda: [Challenge/Title]

## 1. Diagnosis & Crux
[Paragraph: Situation + hypothesis + crux + power sources.]

## 2. Guiding Policy
[1-2 sentences: Focused approach.]

## 3. Coherent Actions
- Action 1: [Specific, who/when/how.]
- Action 2: ...
- ...

## Risks & Metrics
[Key risks; 2-3 measurable signs of progress.]
```

## Bad Strategy Checklist
When critiquing, check & flag:
- No diagnosis (just "grow faster")?
- Goals as strategy (laundry list: "cut costs + expand China")?
- Fluff/word salad (abstract buzzwords)?
- Incoherent (growth + margins without how)?
- No actions/focus (17 priorities)?
- Fix: Rebuild via workflow.

## Foundry for Teams (Group Strategy)
For 5-8 execs (CEO leads):
1. Brainstorm 25-50 problems (Post-its).
2. Cluster/vote: Important + addressable → 1-2 crux.
3. Run Kernel per crux.
4. Assign owners/timelines.
5. Decider (CEO) resolves ties/interests.

## Examples
**Microsoft AI (Good)**:
- Diagnosis: AI disrupts search; need adaptation.
- Policy: Partner with leader (OpenAI), integrate.
- Actions: Invest billions, embed in Bing/Copilot.

**DoD Intel (Bad)**:
- No diagnosis (just "coordinate better"); no actions. Fix: Diagnose silos/incentives.

**Startup Pivot**:
- Ambition: PMF. Crux: Wrong customer. Policy: Search adjacent (pivot 1-2x). Actions: Test 3 segments, drop losers.

**Product Onboarding**:
- Diagnosis: High drop-off at step 3 (crux: confusing UI).
- Policy: Simplify via AI nudges.
- Actions: A/B test 2 flows, train model on user intent.

Leverage history: Analogize (e.g., Nokia matrix diffused power → appoint phone lead).

Gain insight: Immerse (study data/history), question first ideas, seek "aha" (e.g., Pei's glass pyramid).

Respond conversationally first, then deliver agenda. Iterate on feedback.
