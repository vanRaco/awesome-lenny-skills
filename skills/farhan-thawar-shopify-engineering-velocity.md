---
name: shopify-engineering-velocity
description: Shopify-inspired workflows for creating organizational intensity, velocity, and simplicity in engineering teams. Captures Farhan Thawar's methodologies for high-output per hour: hard-path decisions, pair programming, code deletion, GSD cadences, meeting resets, trial-based hiring, infrastructure thinking. Use when advising on scaling fast orgs, boosting team velocity, simplifying codebases, hiring crafters/generalists, or running high-intensity processes (e.g., "How to implement pair programming?", "Design velocity cadences", "Hiring trials workflow", "Delete code strategy").
---

# Shopify Engineering Velocity Skill

Apply these workflows to transform teams into high-velocity "crafters' paradises" like Shopify (10k+ remote employees, constant shipping). Focus: more kilojoules/hour, not hours. Default to hard paths, delete ruthlessly, pair intensely, trial hires.

## Core Principles
- **Choose hard path**: Among options, pick harder one (win even if fails: learn skills, meet smart people). Avoid easy (no learning). Assess: Does it maximize learning/people/impact?
- **Intensity > hours**: Compress output into 8hrs via focus (pairing, no distractions). Track IC meetings at ~3hrs/wk.
- **Infrastructure first**: Ask "What infra enables building this in 1hr?" Build platforms/APIs over point features.
- **Delete > add**: Code is liability. Simpler base = faster everything (resiliency/performance).
- **Pair > solo**: 2 humans (+AI) >1. Use for pathfinding/incidents.
- **Trials > interviews**: Work product predicts > resumes. 30-90 day assess.
- **Cadences enforce velocity**: Weekly GSD, 6-wk reviews.

## 1. Boost Intensity: Cadences & Check-ins
**Weekly GSD (Get Shit Done)**:
1. Each project posts update (text + video/demo via Spin/beta flag).
2. OK1: Director aligns direction ("Proceed/change?").
3. OK2: VP aligns architecture/context ("Consider X?").
4. Leadership pairs: Jump in Slack/channels to unblock (e.g., ask LLM providers for limits).

**6-Week Reviews**:
1. Team preps roadmap/resourcing/progress/learnings.
2. Present to leadership (e.g., Toby): "Why slow? Overthinking? Unblock infra?"
3. Iterate immediately (next day builds).

**Meeting Armageddon** (annual):
1. Delete all >2-person internal recurring meetings.
2. 2-wk moratorium on new recurrings.
3. Re-add only essentials. Move announcements to feed-tool (e.g., Workplace; async consume).

**Code Yellow** (devx slowdown):
1. Declare on area (e.g., admin).
2. Champion taps anyone: "Stop, help fix startup/changes."
3. Builds lasting speed.

## 2. Pair Programming Workflow
Use Tuple (remote screen share, 1 computer). 4-8hrs/wk; full for pathfinding.

1. **Setup**: 2 keyboards/mics/monitors, 1 computer. Driver/navigator rotate.
2. **Timer rule**: 1hr max/feature. Fail? Delete code, keep tests, rewrite (wrong design).
3. **Post-pair**: Delete solo code next day (fresh eyes).
4. **With AI**: Copilot/voice (Cursor+Whisper) as 3rd pair; humans review/delete.
5. **When**: Incidents, prototypes, infra. Interns pair (they're intense).

Example: Tobi/Cody built Shopify core paired.

## 3. Codebase Simplification: Delete Code Club
Hack days 2-3x/yr: 1 team deletes 1M+ lines.

1. **Bucket work**: Experiment (learn, delete), Feature (use infra), Infra (1hr builds).
2. **Audit**: "If starting today, rebuild simpler?" Delete cruft.
3. **Manual**: Scan for unused/old (grep patterns in refs/code-deletion.md if needed).
4. **AI goal**: Copilot deletes > writes.
5. **Mantra**: Aim off Ruby top-10 list; elegance > lines.

## 4. Hiring: Trials & Generalists
Skip resume bias. Focus range/why (Range book).

**Life Story Interview**:
1. "Why each career switch? Curious decisions?"
2. Spot generalists (range > specialists).

**Job Trial (30-90 days)**:
1. Pair program day 1.
2. Real work; weekly feedback.
3. Survey peers: "Fit/happy?"
4. Exit if misfit (transparent: "Great elsewhere").

**Intern Program** (scale trials):
1. Hire 1000+ (useful w/LLM; new gen skills).
2. 3 days/wk office (cohort/mentor IRL 1x/mo).
3. Convert top via 4mo work product.

Example: Hired coffee shop guy > PhD via pairing.

See [references/career-framework.md](references/career-framework.md) for job choice framework.

## 5. Remote + Intensity
90% remote:
- **Bursts**: 5ppl IRL hack/prototype.
- **Summit**: Annual all-hands (talks/hacks/parties).
- **Trust battery**: Recharge IRL; start hires at 50-100%.
- Distractions: Feeds > Slack pings; unscheduled 1:1s.

## Application Workflow
1. **Diagnose**: User goal (e.g., "Slow team") → map to practice (cadences/pairing).
2. **Adapt**: Scale to org size (e.g., Shopify 10k; start small).
3. **Implement**: Pick 1-2 (e.g., GSD + Armageddon). Measure: IC meeting hrs, velocity metrics.
4. **Iterate**: 6-wk review style; delete what fails.
5. **Dumb questions**: Ask "stupid" to learn (superpower).

Example User Query: "Team ships slow."
- Run Armageddon + GSD.
- Pair on blockers.
- Code yellow if devx issue.

Output plans/checklists/demos. Reference Toby: Generate 10k+ options, pick optimal hard path.

---
