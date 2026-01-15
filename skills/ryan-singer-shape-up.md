---
name: shape-up
description: | 
  Shape Up methodology for product development: fixed time appetites (2-6 weeks max), problem framing, collaborative shaping sessions with eng/design/product for clear ~10-part solutions, autonomous team building, and cool-downs. Use when projects drag without visible ends, PRDs/Figma explode on eng contact, estimates fail, or teams want fewer rituals/more ownership. Ideal for scoping features, running virtual shaping, evaluating readiness ("is this shaped?"), piloting cycles, or adapting to real-life (e.g., Scrum teams, large cos, dependencies).
---

# Shape Up Skill

Use this skill to apply Shape Up: transform vague ideas into shippable projects via appetites (fixed time, variable scope), framing (narrow problems), shaping (cross-functional clarity), and autonomous building. Triggers: "Shape this feature", "Plan 4-week cycle for X", "Facilitate shaping session", "Evaluate if Y is ready to build", "Shape Up pilot advice".

Claude already knows product basics—focus on Shape Up procedures. Output shaped plans as markdown with ASCII diagrams. For sessions, role-play participants. De-risk via rabbit holes/time bombs upfront.

## When to Use
- **Pain signals**: Endless sprints without ends; Figma/PRD → eng pushback; "one more sprint"; junior teams lost; PM babysitting builds.
- **Not for**: Tiny tasks (<1 week), full rewrites (frame/reshape first), or unframed blobs ("build calendar").
- **Pilots**: Start with 1 meaningful project (3-6 weeks); senior eng + PM + design; protect capacity.

## Core Workflow
1. **Frame** (upstream PM): Narrow problem from business input.
2. **Set Appetite**: Max time (2-6w); ask "What fits? What trades?"
3. **Shape**: Cross-functional session → diagram (~10 parts).
4. **Bet**: Select 2-3/cycle.
5. **Kickoff**: Team → ≤9 chunks.
6. **Build**: Autonomous; reshape if stuck.
7. **Cool-down**: 1-2w review/integration.

## 1. Framing: Narrow the Problem
Raw idea (e.g., sales: "calendar") → specific itch.
- Ask: Customer struggle? Boundaries (not Google Calendar)? Value slice?
- Output: 1-sentence problem (e.g., "Users can't see empty slots in agenda view to book meetings").
- Example: "Dashboard" → "Sales team needs quick pipeline visibility without deep dives."

## 2. Appetite: Fixed Time, Variable Scope
- Max 6w (foreseeable); shorter for growth (2w).
- Rule: If >6w, unknown bombs explode. Adapt: 4w+2w cooldown = quarterly.
- Trade: "6w eng time → what shippable slice?"

## 3. Shaping Session: Get Clarity
**Run as 3-6h virtual collab** (you facilitate; simulate roles if solo).
- **Who**: Senior eng (knows pipes/bodies), PM (business/why), designer (UX flow). 3 max.
- **Inputs**: Framed problem + appetite.
- **How** (timebox 3h/session; 1-2 sessions):
  1. Brainstorm 2-3 solution ideas (fat marker sketches: boxes/arrows, no pixel-perfect).
  2. Eng spikes code/UI reality (e.g., "3 bank branches? Prioritize 1?").
  3. Test: "Does it solve frame? Fit appetite? ~10 parts?"
  4. Iterate/break ideas; horse-trade (e.g., "Drop multi-day for v1?").
  5. Exit: All nod "I know what to build" → diagram.
- **Tools**: ASCII/whiteboard sim; breadboarding (flows/logic).
- **Bad signs**: >10 parts, vague UI, no eng reality check.
- **Output**: Shaped spec (template below).

**Shaped Project Template**
```
Problem: [1-sentence frame]

Appetite: [X weeks]

Elements: [List 5-10 parts]
1. [e.g., Two-month dot grid]
2. [Tap day → slide-out agenda]

Risks/Rabbit Holes: [e.g., Multi-day events → defer]

ASCII Diagram:
[Month1] [Month2]
  . . .     . . .
Tap → [Agenda: Event1 | Empty | Event2] [New]

Why Ship: [Value]
```

**Example: Basecamp Calendar**
Problem: Users can't see empty spaces in agenda to book.

Appetite: 6w.

Elements:
1. Two-month dot grids (free/busy dots).
2. Tap day → agenda slide-under.
3. Nav left/right.
4. "New" on empty slots.

Diagram:
```
[Aug] [Sep]
● ○ ●     ○ ● ○
     ↓
[Aug 15: Meeting | Empty | Call] [New Event]
```
Result: Clear, buildable; no full calendar bloat.

## 4. Betting Table
For cycle: List candidates; score (value/appetite fit); pick 2-3.
```
| Project | Frame | Appetite Fit | Go/No |
|---------|-------|-------------|-------|
| Cal    | Empty slots | High (6w) | Yes  |
```

## 5. Kickoff: 9-Box Breakdown
Team (2-3: eng/design/fullstack): Translate shape → ≤9 impl chunks (4 days each for 6w).
- Draw 3x3 grid; fill major scopes.
- Review: >9? Reshape. Coaching: Seniors guide juniors.
```
+-----------+-----------+-----------+
| Backend:  | UI: Dot   | Flow:     |
| Slots API | Grid      | Tap→Agenda|
+-----------+-----------+-----------+
| ...       | ...       | ...       |
```

## 6. Building & Cool-Down
- **Build**: No standups/rituals; async updates; meet blockers. Stuck? Reshape (not extend).
- **Cool-down** (1-2w): Integrate, review (what shaped well?), next bets.
- **Circuit breaker**: No raw cuts; if undeliverable, back to shape.

## Real-Life Adaptations
- **Scrum teams**: Pilot 1 project; replace sprint planning w/ shaping.
- **Large cos**: Untangle deps; protect team capacity; align cycles (e.g., 5w+1w).
- **No coder designers**: Eng in shaping mandatory.
- **AI era**: PM upstream (what to build?); AI handles impl details post-shape.
- **PM role**: Frame/shape > chase tickets.

## Evaluate Readiness
Ask: Can eng say "I know what to build"? ≤10 parts? Risks surfaced? If no → reshape.

For pilots: Pick timely problem; frame/shape; protect X weeks. Iterate post-ship.
