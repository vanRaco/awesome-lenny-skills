---
name: high-velocity-ai-product
description: Workflows and methodologies from Captions CEO Gaurav Misra and Snap for operating AI/consumer startups at high speed. Enables weekly marketable feature ships per engineer, public/secret roadmaps, ruthless MVP scoping, technical debt management, company-wide brainstorms, and prioritization via virality. Use when planning/building AI products, roadmaps, shipping cadences, prototyping, or innovating in fast-moving consumer/AI spaces (e.g., "Plan my AI video app roadmap", "Scope MVP for weekly ship", "Run startup brainstorm").
---

# High-Velocity AI Product Operations

Apply Captions/Snap workflows to ship fast, innovate secretly, and outpace competitors in AI/consumer apps. Focus: Solve real user problems for non-pros (e.g., video creation without skills). Prioritize incrementality, virality signals, and strategic debt.

## Core Principles
- **Ship Weekly**: Every engineer ships 1 marketable feature/week (users might pay/subscribe just for it). Ignore table stakes.
- **Roadmaps**: Public (user asks, competitors know) vs Secret (unasked innovations that change behavior).
- **Scope Ruthlessly**: Cut until "useless if cut more". Ship MVP → complaints = demand → iterate next week.
- **Tech Debt**: Take on for speed (future engineers pay); monitor "interest" (1-2% daily time per debt); repay in infra quarters (e.g., Q4).
- **Prioritize by Virality**: Test ideas on social; viral = demand signal.
- **Team**: Cross-functions understand each other (e.g., PMs own to marketing; designers explore first).

## Workflow 1: Weekly Marketable Ship
1. Identify idea with virality potential (social trends, user pain).
2. Design minimally; cut scope:
   - List all elements (UI, integrations, polish).
   - For each: "Remove it—still useful?" Repeat until core.
3. Build MVP (1 week max; use Cursor/Devin for speed).
4. Ship/market (e.g., social post demo).
5. Collect complaints → next week's ships.
   
**Example**: Image-to-video: Cut bg removal/hue/cloud picker → native camera pick only. Ship → users complain "no bg remove" → add next week.

See [references/weekly-ship-template.md](references/weekly-ship-template.md) for checklist/template.

## Workflow 2: Build Roadmaps
- **Public Roadmap** (80% execution):
  1. Aggregate user feedback (support, reviews).
  2. Prioritize by #users affected, ease.
  3. Ship incrementally.
- **Secret Roadmap** (game-changers):
  1. Run quarterly brainstorm (below).
  2. Select unasked ideas from unique insights/tech (e.g., eye contact: shift gaze to camera—Nvidia collab, viral hit).
  3. Prototype/test small (e.g., Snap design engineers).
  4. Launch surprise → measure behavior change.

Keep secret until ship. Balance: Public keeps lights on; secret wins wars.

See [references/roadmap-template.md](references/roadmap-template.md) for dual-roadmap template.

## Workflow 3: Quarterly Company Brainstorm
1. All-hands: Submit ideas (eng/design/marketing/recruiting).
2. Vote/rank top 20.
3. Product team: Assess feasibility/tech/user fit → secret roadmap.
4. Assign owners; ship via weekly cadence.

**Example Output**: Eye contact from brainstorm → first-mover win (copied everywhere).

Use [references/brainstorm-template.md](references/brainstorm-template.md) for agenda/voting sheet.

## Workflow 4: Tech Debt Audit
1. List debts; estimate daily "interest" (% time on bugs/maintenance).
2. Ask: "Future (50th+) engineer solvable?" → Defer.
3. Threshold: If >20% time on interest → repay (e.g., Q4 infra sprint).
4. One-way doors: Invest upfront.

**Heuristic**: Debt runway = value created before interest consumes all eng time.

## Workflow 5: Prototype for Alignment (Scale Orgs)
- Build fast prototypes (design engineers: UX+code).
- Internal release → virality aligns stakeholders (e.g., Snap: VPs chase engineers).
- Test small (e.g., Australia/high schools) → scale if viral.

## When to Start Design/PM First
- PM-first: Known pillar/problem.
- Design-first: Explore surface → PM refines (avoids metrics tunnel vision).

## AI Startup Tips
- Tools: Cursor (daily), Devin (bugs/agents).
- Video AI: Focus storytelling (ads/social) not documentation (deepfakes).
- Marketing: PM owns funnel start (ads=product buttons).

For new tasks: Match to workflow → execute steps → adapt with user feedback. Reference files only if needed (e.g., load template for output).
