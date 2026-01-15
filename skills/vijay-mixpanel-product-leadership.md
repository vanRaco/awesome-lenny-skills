---
name: mixpanel-product-leadership
description: Actionable methodologies from Mixpanel's Head of Product Vijay Iyengar for refocusing on core products, 6-month bet-based planning, modified RICE prioritization with delayed C/E, automated customer feedback loops via data warehouse, server-side event tracking, and design-led architecture. Use when users ask about: (1) Product strategy/roadmaps in SaaS/analytics, (2) Deciding to expand/shrink product lines amid churn/competition, (3) Team refocusing/prioritization, (4) Customer closeness/feedback systems, (5) Analytics implementation best practices, (6) Engineering-to-product mindset shifts.
---

# Mixpanel Product Leadership Workflows

Apply these battle-tested processes from Mixpanel's journey (2009-present): explosive growth via core analytics (Arb database), expansion pitfalls (messaging/data infra leading to 40% churn), refocus (100 features in 2018-19, retention 60%->90%, NPS 16->50), and sustained innovation.

**Trigger this skill when** the query involves product strategy, planning, prioritization, feedback, or analytics in competitive/SaaS contexts. Respond by diagnosing context, selecting relevant workflow(s), and generating outputs (e.g., bets, roadmaps, advice).

## 1. Refocus on Core Product (Crisis Response)

When facing churn/competition due to core gaps (e.g., Mixpanel's 40% revenue churn to rivals):

1. Collect churn reasons from CS/sales (years of data).
2. Group by category (e.g., product features), sort descending by ARR impact.
3. Take top 10 as roadmap; expose every engineer to customers/problems.
4. Reallocate **all** engineers to core (hard no to adjacencies); scrap existing plans.
5. Ship fast: Optimize for speed/clarity (e.g., cohorts, funnels, flows).
6. Measure: Win rates, retention. Transition to design-led once stable.

**Post-speed phase**: Spin design-led stream for holistic architecture (e.g., consistent interactive viz, dark mode; min building blocks like Notion's pages/blocks).

**Expansion rule**: Out-invest core first. Use profits (not people/VC) for ventures. Avoid bolt-ons (e.g., 6th-best CDP) unless #1 in category. Killing mild successes is 10x painful.

**Example output** (for user: "We're churning to Amplitude"):
```
Top Churn Gaps (ARR-sorted):
1. Missing cohorts ($X ARR): Engineer bucket -> Build behavioral cohorts from any report.
2. Weak funnels ($Y ARR): ...
Roadmap: 100 features in 12mo. All-in on core analytics.
```

## 2. 6-Month Bet Planning

Organize cross-functional EPD teams around long-lived problems (e.g., power vs. simplicity tension).

1. Leadership writes strategy memo: Company goals, product pillars (6mo horizon).
2. Teams pre-work (2w): Consume quant/qual data, ideate bets.
3. High-bandwidth ideation (2w sprint): Leadership joins jam sessions/Figma, co-create (messy OK for 10-12 bets).
4. Finalize per bet: Notion page with template below.
5. Roadshow: Present to company for feedback.
6. Link artifacts: Notion bets DB + 1-slide/bet deck + exec plan (seq/staffing/deps).

**Bet Template** (create Notion DB/page per bet):
```
Problem: [e.g., Users want power + simplicity]
Evidence/Demand: [Churn data, NPS]
Reach/Region Impact: [Users affected, $ARR]
Success Metrics: [e.g., Retention +10%]
Hypothesis: [Solution bet]
Plan to Win: [Rough line, 6w appetite]
```

**Example**: Core analysis team bet on interactive viz consistency.

## 3. Prioritization (RICE+)

Standard RICE (Reach, Impact, Confidence, Effort) traps high-reach/impact ideas low due to murky C/E.

1. List ideas in Notion table.
2. Score Reach/Impact first; rank high-reach/impact top (ignore C/E initially).
3. For top 3-5: Commit 1w exploration (eng/design in room) to clarify C/E paths.
4. Re-score full RICE; mix innovative/incremental/debt bets.
5. Appetite scoping: Set base timebox (e.g., 6w), explore ±2w variants for efficient frontier. Peel to core problem.

| Idea | Reach | Impact | C | E | Score | Appetite |
|------|-------|--------|---|----|-------|----------|
| Interactive Viz | High | High | Med | Low | 150 | 6w (+2w dark mode) |

**Check-in**: Post-timebox, honest: Continue or kill?

## 4. Customer Feedback Loops (Zero-Gatekeeper)

Scale direct access (works at Mixpanel scale: 20min/day read).

1. Centralize in BigQuery: ETL gaps/NPS/Twitter/win-loss/sales notes.
2. Enrich: ARR, CSM, account info.
3. Reverse ETL (Census/Hightouch): Push realtime to Slack (feed) + Notion (tagged DB).
4. Culture: Engineers/design react 📧 → email customer (5 whys). No PM gatekeep.
5. Balance: Ignore knee-jerk redesign hate; aggregate for signals.

**Stack**: BigQuery → Census → Slack/Notion/Figma. Enables PQL alerts, internal tools via SQL.

## 5. Analytics Setup (Server-Side Default)

Avoid client SDKs (20-30% drop, platform dupes, version lag).

1. Track server-side: Log events with user ID (cross-platform, 100% control).
2. Benefits: Matches internal DBs, instant updates, "events = structured logs".
3. Warehouse central: Snowflake/BigQuery for all data (PLG/S&M/product).
4. Model as events (universal: sequences, segments).
5. UI layer: Pull trusted events for fast exploration (Mixpanel future).

**Migration steps**:
```
1. Audit client tracks → map to server logs.
2. Implement: POST /track {user_id, event, props} from API handlers.
3. ETL to warehouse.
4. Integrate analytics tool (e.g., Mixpanel warehouse connector).
```

## Mindset Shifts

- Eng→Product: Unlearn hard "no"; try "yes" 10min earnestly, document path.
- Design: Decouple for architecture sprints (e.g., 3mo no tactical pixels).

**Apply**: Diagnose user context → Pick workflow → Output tailored plan/artifacts → Suggest metrics/next steps.
