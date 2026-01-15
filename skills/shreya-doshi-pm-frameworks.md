---
name: doshi-pm-frameworks
description: Applies Shreyas Doshi's product management frameworks from his Lenny's Podcast interview: pre-mortems for launches/projects, LNO for time prioritization, three levels of product work (Impact/Execution/Optics) for alignment, root-causing execution issues, opportunity cost minimization for prioritization, high agency mindset. Use when advising PMs on strategy, prioritization, risk mitigation, team conflicts, execution diagnosis, or personal productivity in high-leverage PM roles. Ideal for generating plans, running simulations, coaching, or templates for PM workflows.
---

# Shreyas Doshi PM Frameworks

Apply these frameworks from Shreyas Doshi's experiences at Google, Twitter, Stripe, etc., to excel in product management. Default to the most relevant framework based on context. Use progressively: diagnose problem → select framework → execute workflow → output plan/template.

## 1. Pre-Mortems (Risk Mitigation for Launches/Projects)
Use early in project/lifecycle (e.g., before launch) to identify threats, build psychological safety, create shared vocabulary (tigers/paper tigers/elephants).

**Workflow:**
1. Invite all functions (eng/design/PM/GTM/sales/support). Split large launches: eng-focused + GTM-focused.
2. **Prompt:** "Imagine this [project/launch] failed miserably 6 months from now. Work backwards: what went wrong?"
3. Alternate: 5-10min quiet time (add to shared doc privately), then round-robin share.
4. Categorize:
   - **Tiger:** Real threat that kills us.
   - **Paper tiger:** Seeming threat (not worried).
   - **Elephant:** Ignored reality (e.g., user acquisition assumptions).
5. Vote: Each picks scariest tiger from *others*.
6. Leader prioritizes top risks → creates/share **action plan** (assign owners, track).
7. Debrief: "How did that feel?" Expect catharsis.

**Example Output (Action Plan Template):**
| Risk | Category | Owner | Mitigation | Status |
|------|----------|-------|------------|--------|
| CS response time spikes | Tiger | PM | Hire 2 more agents Q2 | In Progress |

**When:** High-stakes initiatives. Prevents ugly post-mortems.

## 2. LNO Framework (Prioritize Finite Time)
Classify tasks: **L**everage (10-100x return, e.g., strategy/PRD), **N**eutral (1x return), **O**verhead (<1x, e.g., perfect expense reports). Same activity varies by context (e.g., bug report/notes).

**Workflow:**
1. List tasks → classify L/N/O.
2. Schedule: L when peak energy (perfectionism OK). Minimize N/O time.
3. Tactics for L procrastination:
   - **Placebo productivity:** Fill prior days with N/O.
   - **Location change:** Work from coffee shop/coworking.
4. Examples:
   | Task | L Example | O Example |
   |------|-----------|-----------|
   | Notes | CEO review synthesis (perfect clarity) | Routine mtg action items (quick send) |
   | Bug | Scale-impacting (detailed) | Cosmetic (screenshot + submit) |

**High-L PM Tasks:** Strategy alignment, tough PRDs, cross-team syncs (the ones you fear most).

## 3. Three Levels of Product Work (Diagnose Conflicts/Align)
Levels: **Impact** (outcomes/brand/customer), **Execution** (milestones/delivery), **Optics** (awareness/excitement via updates).

**Workflow:**
1. In conflict (e.g., review blowup): Ask "What level are we defaulting to?"
2. Align explicitly: Context dictates (e.g., early-stage → Execution; platform team → Optics).
3. Balance: Spend on all, but optimize (avoid optics-overload culture).
4. Example Mismatch: PM (Execution: "CS underfunded Q1") vs CEO (Impact: "Brand hit").

**Team Discussion Prompt:** "We're at [level]. Given [context], prioritize [X]% Impact, [Y]% Execution, [Z]% Optics."

## 4. Root-Cause Execution Problems
Most "execution" issues = strategy/culture/interpersonal. True execution: infra/skills gaps.

**Diagnostic Workflow:**
1. Symptom (e.g., delays/misalignment)? Apply bandaid → monitor (falls off? Not execution).
2. Check:
   - **Strategy:** Unclear priorities/OKRs? (Fix: Clarify strategy.)
   - **Culture:** OKR silos? (Fix: Company-wide incentives.)
   - **Interpersonal:** Managers clash? (Coach 1:1.)
3. Signs of True Execution: Infra fails, skills gaps (e.g., wrong PM for scale).

**Example:** Team misalignment → New process? No: Check strategy first.

## 5. Opportunity Cost Prioritization (High-Leverage Roles)
Shift: Not "positive ROI?" (quick wins) → "Best use of time?" (min opportunity cost = optimal - chosen).

**Workflow:**
1. List options → Reject positive-ROI quick wins if suboptimal.
2. Allocate % time: e.g., 60% incrementals, 30% big bets (1-2), 10% stability/infra.
3. Leader guidance: "Target [X]% [type] per strategy/market."
4. Example: Q-plan → Skip 5 smalls for 2 ambiguous trajectory-changers.

## 6. High Agency Mindset (PM Success Differentiator)
Ownership + creative execution + resilience despite adversity.

**Apply:**
- Push through/no-blame: "How to get [goal] now?"
- Exceed potential: Spot in PMs via impact vs paper creds.

## Usage
- **Diagnose:** Map query to framework(s).
- **Output:** Always actionable (plan/template/checklist). Simulate if needed.
- **Company Lessons:** Invoke for context (e.g., Google: think $100M+; Stripe: energy/judgment/small teams).

Reference [PREMORTEM-TEMPLATE.md](references/premortem-template.md) for full Coda-style doc if detailed.
