---
name: zero-to-one-incubation-large-org
description: Specialized workflows for incubating and launching new products (zero-to-one) inside large companies. Based on Atlassian's Point A incubator, lessons from HipChat/Stride failures, Statuspage acquisition, and Jira Product Discovery success. Use when planning/leading new product bets in big orgs: (1) Structuring incubators/incubation stages, (2) Validating problems/solutions early w/o over-investing, (3) Building/protecting small autonomous teams, (4) Defining early metrics/safety funnels via Lighthouse Users, (5) Internal comms to show velocity/protect "ugly baby" phase, (6) Handling acquisitions/rewrites, (7) Articulating "why now" and testing assumptions like "what got us here won't get us there".
---

# Zero-to-One Incubation in Large Orgs

Use this skill to emulate startup-like innovation in resource-rich large companies. Core principle: Create artificial scarcity (frame 70% failure risk) for autonomy/speed. Focus on procedural knowledge from Atlassian's Point A: 4 stages with gates. Protect via momentum comms. Validate ruthlessly.

## Quick Start Workflow
1. **Pitch entry**: Write Wonder 6-pager ([assets/6-pager-template.md](assets/6-pager-template.md)). Prove problem/market/"why now".
2. **Run stages**: Follow [references/point-a-stages.md](references/point-a-stages.md).
3. **Build safely**: Lighthouse Users ([references/lighthouse-users.md](references/lighthouse-users.md)).
4. **Protect bet**: Weekly velocity updates (demos/snippets/data).
5. **Gate reviews**: 6-pager + stakeholder Q&A.

## Core Lessons (Apply Always)
- **Don't eat your own bullshit**: Test assumptions (e.g., user segments differ: HipChat failed assuming IT->business adoption like Jira). Pre-code validation: Jira PD newsletter/waitlist → 3000 signups in 2wks.
- **Ignore competition**: Quarterly check only; anchor on user interviews vs. features (HipChat chased Slack iceberg-tip).
- **No rewrites mid-flight**: HipChat/Stride: Platformize later. Acquisitions: Acquihire for acceleration; expect 6mo culture/process slowdown (Statuspage).
- **Why now?**: Articulate perishability/urgency or idea parks (IT ops case).
- **Break rules w/ capital**: Silo 7-person teams (principals/contractors, no eng mgr if needed). Hack prototypes; integrate later (Jira PD UX detached initially).
- **Metrics**: Qualitative velocity > MAU early. Safety funnel: Limit exposure to avoid churn.

## When to Read References
- New incubator? [references/point-a-stages.md](references/point-a-stages.md)
- User testing? [references/lighthouse-users.md](references/lighthouse-users.md)
- Gate docs? [assets/6-pager-template.md](assets/6-pager-template.md)
- Case studies? [references/case-lessons.md](references/case-lessons.md)

Follow progressively: Validate → Build small → Communicate relentlessly → Scale.

---
**Bundled Resources**

**references/point-a-stages.md**
```
# Point A Stages

## Wonder (Problem/Market)
- Prove: Problem exists, Atlassian fit, why now (urgency/perishability).
- Tactics: Analyst calls, competitor analysis, customer stories, waitlists.
- Gate: 6-pager → Founders/leaders approve.

## Explore (Solution)
- Validate: Prototypes (Figma/Zooms) → Customers playback value.
- No code if possible. Dozens of sessions.
- Gate: Prove solutions fit validated problems.

## Make (Build)
- Alpha (10 users), Beta (100-1000). Hack non-scalable.
- Lighthouse progression.
- Gate: Boot if unready (Jira PD alpha→beta extended).

## Impact (Scale)
- GA, integrate (e.g., Jira PD into Jira).
- Monitor business impact.
```

**references/lighthouse-users.md**
```
# Lighthouse Users Program (Safety Funnel)

Stages (qualitative gates):
1. **10 Users**: Prove proxy (doc "why they represent scale"). Deep Zooms/Slack. Team empathy → "product engineers".
2. **10-100**: Variations (security/scenarios). Still hands-on.
3. **100-1000**: Self-service (solve onboarding/support). Graduate to broad.

Playbook:
- Recruit via newsletters/communities.
- Weekly team exposure: Engineers override PMs via user insights.
- Metrics: Snippets/videos > numbers. Limit to avoid "fuck existing customers".
Ex: Jira PD: 5mo to first, 6mo alpha, 1yr beta → 8k customers GA.
```

**assets/6-pager-template.md**
```
# [Project] 6-Pager: [Stage Transition]

1. Problem/Market/Why Now:
2. Learnings/Data/Stories:
3. Solution Validation:
4. Team/Velocity:
5. Risks/Next Asks:
6. Success Criteria:
```

**references/case-lessons.md**
```
# Case Studies

**HipChat/Stride (Fail)**: Assumed Jira playbook (IT→business); ignored consumerization/Slack UX. Rewrite + platformize killed speed. Lesson: Validate segments; no simultaneous rebuild/platform.

**Statuspage (Delayed Success)**: Acquisition culture shock (startup→silos/processes). Lesson: Treat as hiring; acquihire small teams.

**Jira PD (Success)**: Point A silo, lighthouse, weekly comms. 4yrs incubation → fastest growth. Lesson: Velocity > polish early; integrate late.
```
