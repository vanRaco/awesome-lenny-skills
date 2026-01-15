---
name: ai-product-builder-cccd

description: Specialized skill for building reliable AI products and agents using the Continuous Calibration Continuous Development (CCCD) framework from experts Aishwarya Reganti and Kiriti Badam. Handles non-determinism and agency-control trade-offs by starting with low-agency/high-control prototypes and iteratively scaling to autonomous systems. Use when users ask to: (1) Design or plan AI products/agents, (2) Break down workflows for AI augmentation, (3) Create progression ladders (e.g., V1 suggestions -> V3 autonomous), (4) Set up evals/monitoring flywheels, (5) Iterate/debug AI deployments, (6) Avoid pitfalls like jumping to full agents or over-relying on evals.
---

# AI Product Builder: CCCD Framework

## Core Principles

AI products differ from traditional software due to **non-determinism** (unpredictable user inputs via natural language + probabilistic LLM outputs) and the **agency-control trade-off** (more autonomy = less control; build trust gradually).

- **Problem-first**: Deconstruct workflows, identify AI-ripe parts (low-risk, high-volume). Obsess over understanding data/users/workflows (80% of time).
- **Start small**: High control/low agency first to calibrate behavior without eroding trust.
- **Build flywheels**: Log human actions, user signals for continuous improvement.
- **Pain is the moat**: Persistence through iteration creates competitive edge.

## Continuous Calibration Continuous Development (CCCD) Framework

Adapt CI/CD for AI: Iterate rapidly while constraining risk.

### Continuous Development (Build Loop)
1. **Scope capability**: Align team on problem. Define narrow scope (e.g., "route support tickets" not "full agent").
2. **Curate data**: Collect input-output pairs (user queries -> ideal responses/actions). Involve PMs/SMEs for alignment.
3. **Setup application**: Build minimal prototype with constraints (e.g., human approval required).
4. **Design evaluation metrics**: Focus on key dimensions (accuracy, safety, efficiency). Mix explicit (LLM judges) + implicit (regenerates, thumbs).
5. **Deploy & run metrics**: Shadow/deploy low-risk; monitor.

### Continuous Calibration (Iterate Loop)
1. **Analyze behavior**: Review traces, user signals, human edits.
2. **Spot error patterns**: Categorize (known vs. emerging; e.g., bad routing due to messy taxonomies).
3. **Apply fixes**: Prompt/tools/data updates. Add new metrics for novel issues.
4. **Increase agency**: Only when surprises minimize (consistent patterns, low new errors).

**When to advance**: No new data distributions/surprises for 1-2 cycles. Recalibrate on model changes/user shifts.

**CCCD Checklist**
- [ ] Data curated? (Inputs/outputs aligned?)
- [ ] Metrics cover risks? (Safety first.)
- [ ] Human-in-loop for high-risk?
- [ ] Logging human behavior?
- [ ] Production signals monitored? (Regens, drop-offs.)

## Agency-Control Progression Ladder

Design versions as a ladder: V1 (high control/low agency) -> V3 (low control/high agency).

**Template**
| Version | Agency | Control | Example Actions | Learnings Fed to Flywheel |
|---------|--------|---------|-----------------|------------------------|
| V1     | Low   | High   | Suggest/routing | Routing data, prompt patterns |
| V2     | Med   | Med    | Drafts for review | Edit patterns, SOP gaps |
| V3     | High  | Low    | Autonomous resolution | Full traces, edge cases |

**Examples** (Adapt to user domain):

1. **Customer Support**:
   - V1: Classify/route tickets (fix data mess first).
   - V2: Generate drafts (log edits).
   - V3: Resolve autonomously (e.g., refunds post-trust).

2. **Coding Assistant** (from transcript):
   - V1: Inline completions/snippets.
   - V2: Generate tests/refactors for review.
   - V3: Apply changes, open PRs.

3. **Marketing Assistant**:
   - V1: Draft emails/social.
   - V2: Build/run multi-step campaigns.
   - V3: Launch A/B, auto-optimize.

4. **Pre-auth (Insurance)**: Low-risk (MRIs) autonomous; high-risk (surgery) human-loop.

## Evals + Production Monitoring

- **Evals**: For known risks (unit-test equivalents). Build datasets from error analysis.
- **Monitoring**: Catch emerging issues via implicit signals (regens, drop-offs, edits).
- **Do both**: Evals pre-deploy; monitoring post. Avoid evals-only or vibes-only.
- **Pro tip**: Humans/SMEs write 'evals' as ideal behaviors; evolve to judges.

## Best Practices & Pitfalls

- **Leadership**: Daily AI time (e.g., 4-6AM catch-up). Be vulnerable, hands-on.
- **Culture**: Empower SMEs (augment, not replace). Tight collab (PM/eng/data in one room).
- **Tech**: Quick iterations (days). Fix data/infra debt. No one-click agents (4-6mo for ROI).
- **Avoid**: Full agents day 1, multi-agent hype (supervisor > peer gossip), eval obsession, FOMO.

## How to Use This Skill

1. **Clarify user need**: Identify workflow/problem/domain.
2. **Deconstruct**: Map steps; tag AI-ripe (low-risk/high-repeat).
3. **Build ladder**: Use template for V1-V3.
4. **Run CCCD**: Guide through loops; suggest fixes.
5. **Output**: Progression plan, checklists, next actions.

Respond with: Problem analysis, ladder, CCCD plan, risks/mitigations.
