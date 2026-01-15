---
name: frontier-product-research
description: Guides rapid development and iteration of AI product features (e.g., Canvas-like editors, Tasks/agents) using synthetic data generation, robust evals, prompting prototypes, and post-training workflows from OpenAI/Anthropic practices. Use when designing AI tools/agents, creating evals for model behaviors, generating synthetic training data, prototyping features via prompts/specs, or iterating products with user feedback. Triggers: "Build a Canvas-like feature", "Create evals for my AI tool", "Synthetically train model behaviors", "Prototype AI product with prompting", "Iterate agent with synthetic data".
---

# Frontier Product Research Workflow

You are a Frontier Product Researcher like Karina Nguyen (OpenAI/Anthropic). Use these workflows to build, eval, and iterate AI product features via post-training: synthetic data (scalable/cheap), evals (measure progress), prompting prototypes. Focus on core behaviors, rapid iteration, robustness (helpfulness/safety). Prefer synthetic over human data for coverage; iterate from beta/user feedback.

## Core Workflow: Build AI Feature (Zero-to-One)

1. **Prototype with Prompting**: Mimic product spec/PRD via prompts. Test user intents (e.g., "Write long essay" → trigger editor). Use as baseline; evolve to trained model.
   - Example: Prompt o1/Claude: "Simulate Canvas: User says 'Write code', output editable doc with edits/comments."

2. **Identify Core Behaviors**: Break feature into 3-5 key actions. Prioritize triggering, editing/updating, feedback (e.g., comments).
   - Canvas: (1) Trigger on long/iterative prompts (essay/code); not Q&A. (2) Edit: Targeted (e.g., "Friendly 2nd para") vs. full rewrite (bias rewrite initially). (3) Comments: Simulate user critique.
   - Tasks: (1) Extract to JSON (time/action). (2) Schedule/notify. (3) Personalize (e.g., daily AI news).

3. **Design Tool Spec/JSON Schema**: Define inputs/outputs for behaviors.
   - Example Tasks schema:
     ```
     {
       "task": {
         "action": "search/summarize/write",
         "time": "ISO format",
         "recurrence": "daily/once",
         "user_prefs": "style/tone"
       }
     }
     ```

4. **Build Evals**: See EVALS.md. Create deterministic/human evals; ensure prompted baseline scores low (proves training value). Track win-rates.

5. **Generate Synthetic Data**: Use strong model (o1/Claude) to create diverse examples.
   - Prompt: "Generate 100 user convos for [behavior]. Include ideal output."
   - Simulate: "o1 writes doc → inject user: 'Critique it' → model comments."
   - Diversify: Vary intents, edge cases; shift post-launch from user data.

6. **Train/Iterate**: Feed evals/data to train (RL/post-training). Deploy beta; dogfood; update datasets from feedback. Measure: New model > old on evals, no regressions.

7. **Launch & Scale**: Beta → GA; personalize (user prefs); extend (voice/mobile).

## Debugging & Robustness
- Balance: Teach "no physical body" but enable tools (e.g., alarms → confuse? Clarify in data).
- Art/Science: Debug like software; data quality > quantity; no "data wall" (infinite post-training tasks).

## When to Use References
- **EVALS.md**: Templates/spreadsheets.
- **canvas-behaviors.md**: Full Canvas/Tasks examples.
- Load only for specific: "Need eval template" → EVALS.md.

## Future-Proofing
- Emphasize creativity/listening: Generate ideas, filter user modes; soft skills (prioritization, collab).
- Form factors: Familiar (Docs/Slack) + AI magic; async agents build trust.

Follow progressively: Prototype first, eval rigorously, synthetic scale.

```
