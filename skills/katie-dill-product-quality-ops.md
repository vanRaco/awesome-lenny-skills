---
name: product-quality-ops
description: Stripe-inspired skill for operationalizing product quality and design excellence at scale. Implements "Essential Journeys" program: select/own critical user journeys, conduct quarterly "walk the store" audits, friction log issues, score via usability/utility/desirability rubric, calibrate in multidisciplinary reviews (PQR). Includes Performance = Potential - Interference for team scaling, embedded org design, shared work decks, hiring designers, ROI arguments (e.g., 10.5% revenue from checkout polish). Use when: (1) Preventing quality regression in growing products, (2) Aligning eng/prod/design on excellence, (3) Auditing journeys for friction/beauty, (4) Scaling design teams hypergrowth-style, (5) Justifying design ROI, (6) Building trust via craft (beauty enhances functionality/trust/usability).
---

# Product Quality Ops

Implements Katie Dill's (Stripe Head of Design) methodologies for maintaining "meticulous craft" across hypergrowth products. Quality regresses without deliberate processes—counter it via journeys, audits, and alignment. Quality = growth: e.g., Stripe checkout polish fixed 99% e-comm errors → 10.5% revenue lift.

## Quick Start: Run an Essential Journeys Audit

1. **Identify 15 critical journeys**: Map top user paths (e.g., onboarding → activation → retention). Prioritize by business impact/support volume.
2. **Assign owners**: Triad per journey (1 eng lead, 1 PM, 1 designer).
3. **Walk the store** (quarterly): Simulate user flow (Google → site → docs → dashboard). Log frictions.
4. **Score & act**: Use [quality-rubric.md](references/quality-rubric.md). File bugs, prioritize in planning.
5. **Calibrate**: Multidisciplinary PQR meeting—debate scores, align bar.
6. **Track**: Dashboard scores over time; iterate processes.

Adapt cadence (e.g., monthly for startups). Multidisciplinary: eng spots perf, design spots craft.

## Core Workflow: Essential Journeys Program

Prevents "house regression" (one room polished makes others look worse) and silo drift.

### Step 1: Select & Own Journeys
- Brainstorm 15 (arbitrary but trackable; covers breadth).
- Examples: Stripe—onboarding, checkout, invoicing; yours—signup → first purchase → dashboard analytics.
- Assign triads: Eng/prod/design leaders own quality holistically.
- Document in shared dashboard (e.g., Google Sheet: journey, owners, last score/date).

### Step 2: Walk the Store (Quarterly per Triad)
- **As user**: Start external (search), flow end-to-end (no insider knowledge).
- **Log frictions**: Use [friction-log-template.md](references/friction-log-template.md). Screenshot + note + tag (nice touch/P0 bug/severity).
- **Holistic lens**: Check load times, consistency, mental model fit.
- Triad does together: Diverse eyes (eng: perf; design: beauty; PM: goals).

### Step 3: Score with Rubric
- Load [quality-rubric.md](references/quality-rubric.md).
- Dimensions: Usability (easy?), Utility (valuable?), Desirability (beautiful/trustworthy?), Surprisingly Great (delight?).
- Summary color: Green (exceeds), Yellow (solid), Red (broken).
- Qualitative judgment—hire for this; avoid number-gaming.

### Step 4: Act & Calibrate
- File bugs/reach owners immediately.
- PQR (Product Quality Review): Triads present to leaders (design/eng/prod execs, ~10 ppl).
  - Debate: "That feels redder" or "Hits mark."
  - Upstream: Spot process gaps (e.g., SEO misaligns journeys).
- Planning: No fixed % time—culture/trust drives prioritization. Tie to OKRs; celebrate quality wins (e.g., support reduction).

### Benefits (Transcript-Proven)
- Converts skeptics: Eng/PMs feel pain firsthand → buy-in.
- Ties to metrics: Clear buttons → fewer support tickets → revenue.
- Cascades: Leaders model → org-wide empathy.

## Supporting Practices

### Scale Teams: Performance = Potential - Interference
- **Boost Potential**: Hire/develop (taste > tools); ladders emphasize craft.
- **Cut Interference**:
  | Interference | Fix |
  |--------------|-----|
  | Silos | Embed designers with eng/prod by feature (e.g., rider team). Keep design studio for community (weekly syncs). |
  | Opacity | Monthly [shared work deck](references/shared-deck-instructions.md): Screenshots/prototypes (WIP, medium/large projects). Share cross-org. |
  | Process drag | Run "hot" → diagnose → evolve (e.g., break locked design rooms). |

### Argue ROI: Quality = Growth
- Baseline → Exceeds: Functionality + beauty (trust/usability/delights).
- Examples:
  - Checkout: Fix errors → 10.5% revenue (powers Amazon/Shopify).
  - Onboarding: Clarity → activations up.
- Analogy: Gym (one day ≠ abs, but compounds); cars (stitching distinguishes luxury).
- Beauty facts: Enhances use (Sagmeister book); Penn Station vs. Grand Central tweets.

### Hire Designers
- Prioritize: Taste/judgment, humility, hustle/chutzpah.
- Question: "Proudest work?" (reveals motivations).
- Early-stage: Doer (junior executor) + senior advisor.
- Context-fit: Dense power tools (Stripe) vs. sparse consumer.

### Set Vision: Reach for Stars, Land on Moon
- Sketch 11-star journey (ideal end-state prototype).
- Ship sequenced (test first piece); avoid incremental traps.

## When to Adapt
- Small teams: 5 journeys, monthly walks.
- No design org: All-hands walks.
- Measure success: Score trends, support drops, NPS lifts.

Load references only as needed (e.g., rubric for scoring).

---
