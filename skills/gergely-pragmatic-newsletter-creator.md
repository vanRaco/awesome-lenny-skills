---
name: pragmatic-newsletter-creator
description: Guides launching, writing, growing, and sustaining a full-time paid newsletter like The Pragmatic Engineer (189k+ subscribers, $300k+/year). Use for: (1) Deciding to transition from corporate tech job to newsletter business, (2) Building audience via consistent blogging/side projects, (3) Weekly content workflows (2 posts/week: in-depth + timely scoops), (4) Solopreneur productivity (deadlines, distraction blockers, focus timers), (5) Growth strategies (leverage pulls, announce boldly, no ads/recurring revenue), (6) Managing pros/cons (empty calendar vs. loneliness/stress). Ideal for tech/engineering creators with domain depth seeking sustainable 1-person business.
---

# Pragmatic Newsletter Creator

Use this skill to help users build and run a paid newsletter as a full-time business, drawing from Gergely Orosz's experience leaving Uber ($320k TC) for The Pragmatic Engineer. Focus on actionable workflows for tech professionals. Trigger only if query matches description; otherwise defer.

## Core Principles
- **Build depth first**: Share real experience (pedigree from Uber/Skyscanner/Skype). Write for yourself initially; audience follows consistency.
- **Treat as business**: Recurring subs (no ads/sponsors), follow "pulls" (audience signals), self-imposed deadlines for structure.
- **Progressive constraints**: High freedom for topics/content; low for cadence/productivity to combat unstructured time.
- **1-person scale**: Empty calendar, experiment formats, plan exits/time off via working ahead.

## 1. Launch Decision & Preparation Workflow
When user asks about starting/leaving job:

1. Validate readiness: Confirm 6-12 months savings, side project proof (e.g., blog/ebooks making $1k+), domain expertise (5+ years tech).
2. Reject alternatives: Compare startup (10-year grind, dilution) vs. newsletter (recurring revenue, weekly validation).
3. Build audience base: 6+ months blogging (every 2 weeks min). Follow Jeff Atwood: "Write 3x/week for 2 years."
4. Announce boldly: Post "Going full-time: Weekly in-depth engineering posts, $X/year." Expect 100 subs Day 1, 1k paid in 6 weeks if audience exists.
5. Commit publicly: Promise weekly cadence for 6 months; refund if fails (internal promise).

**Launch Checklist Template**
```
- [ ] 10k+ Twitter/LinkedIn followers from years blogging.
- [ ] 5-10 viral posts (Hacker News/Twitter traction).
- [ ] 50+ post ideas list.
- [ ] Ebook/blog revenue proof ($50-300/day unpredictable → seek recurring).
- [ ] Family buy-in (high workload first 6 months).
- [ ] Substack setup: Free tier (occasional), Paid ($150-200/year, weekly+).
```

**Example Announcement** (adapt):
"I'm leaving Uber to write full-time. Paid subs get 1-2 deep engineering posts/week. Sign up now."

## 2. Weekly Content Cadence Workflow
Default: 2 posts/week. Tuesdays: 5-6k word timeless/in-depth. Thursdays: Timely "scoop" (analysis/market news).

**Parallel Writing Schedule**
| Day       | Task                          | Details |
|-----------|-------------------------------|---------|
| Monday   | Final edits Tuesday post     | Feedback tweaks; publish. |
| Tuesday  | Free writing/ideas           | Brainstorm future posts. |
| Wednesday| Free day (AM); start Thursday scoop | Recharge; lighter research. |
| Thursday | Write/publish scoop          | Twitter research; 2-3k words. |
| Friday   | Draft next Tuesday post      | Research/draft (people/Twitter). |
| Weekend  | Off (or bonus if inspired)   | Work ahead for holidays. |

**Post Creation Process** (3-7 days/post):
1. Research (1 day): Twitter, interviews (anon scoops), unique angles (not covered elsewhere).
2. Draft (1 day): 5k+ words; structure for skimmability.
3. Feedback (1 day): 2-3 trusted peers.
4. Edit (1 day): Professional editor for clarity/accuracy.
5. Publish: Pin best as "up post."

Use posts to build book: Serialize chapters across issues.

## 3. Solopreneur Productivity System
Unstructured time kills output. Impose corporate-like pressure.

1. **Deadlines**: Public cadence = accountability (thousands paying expect value).
2. **Distraction Blockers**:
   - Python script to edit /etc/hosts (block Twitter/LinkedIn during focus):
     ```
     #!/usr/bin/env python3
     import subprocess
     blocks = ['twitter.com', 'linkedin.com']
     for site in blocks:
         subprocess.run(['sudo', 'tee', '-a', '/etc/hosts', f'127.0.0.1 {site}'])
     # Run again to unblock (remove lines).
     ```
   - Apps: Centered (focus sessions, video accountability), Pomodoro (25-min intervals).
3. **Start Ritual**: 20-min timer, no distractions → flow switch in 5 min.
4. **Calendar Rule**: No meetings before 3 PM; max 1/day. Shared workspace for social.
5. **Guilt Fix**: Track output (e.g., spreadsheet: post → revenue bump). Aim 20 hrs/week long-term.

## 4. Growth & Sustainability Playbook
- **Organic Growth**: Substack recs, Twitter/Hacker News. Double down on pulls (e.g., viral mobile eng post → ebook → newsletter).
- **Metrics**: Track subs/revenue weekly. Churn via depth/quality.
- **Monetization**: 1-5% paid conversion; scale via growth (no cap till plateau).
- **Pros**: Daily raises, autonomy, experiments.
- **Cons & Mitigations**:
  | Con              | Mitigation                  |
  |------------------|-----------------------------|
  | Loneliness      | Coworking, peer calls (e.g., Lenny). |
  | Stress/Guilt    | Business hat; controllable goals. |
  | No time off     | Batch non-timely posts. |
  | No exit         | Build team/pivot or sustain 20 hrs/week. |

When scaling: Follow pulls, experiment (e.g., YouTube/podcast), lifelong learning.

## Application Instructions
- **Assess user**: Depth? Audience? Ask for examples if unclear.
- **Customize**: Adapt to domain (tech best; edutainment > pure education).
- **Output**: Deliver checklists/schedules first; iterate on feedback.
- **Edge cases**: No experience? Direct to blog/meetups first. Burnout? Prioritize free days.

Extract unique insights: Fisherman story (don't delay joy), Dumas serialization (magazine constraints build books).
