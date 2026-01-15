---
name: substack-product-growth
description: Specialized workflows for Substack-style product building, growth hacking (e.g., writer-curated recommendations driving 1/3 new subs), small-team structuring (writer/reader/growth focus), principled prioritization (user control), feature pilots ("build with users"), and creator success advice. Use when helping users: (1) start/grow newsletters on Substack/creator platforms, (2) design network effects/discovery without algorithms, (3) structure PM teams in founder-led startups, (4) apply direct-subscription economics, or (5) transition tools to ecosystems.
---

# Substack Product & Growth Mastery

Apply these workflows from Sachin Monga (Substack Head of Product) to build, grow, and scale creator platforms or newsletters. Focus on principles: maximize writer/reader **control**, direct subscriptions over ads, supply-driven demand. Avoid algorithms; prioritize human-curated network effects.

## Core Principles
- **User Control**: Default to options giving writers control over content/audience, readers over discovery/experience.
- **Build with Users**: Pilot with 10-100 select users (e.g., Product Lab); iterate before broad rollout.
- **Timeless Teams**: Orient around customers (writers, readers, growth), not surfaces (app/dashboard).
- **Prioritization**: High-impact/low-effort; sequence to unlock network effects (tool → ecosystem).
- **Growth Mindset**: Just start; open optionality (monetize early, take breaks); subscribers are forgiving/high-intent.

## Workflow 1: Start & Grow a Substack/Newsletter
For users wanting to launch or scale.

1. **Sign Up & Prototype**: Go to substack.com/start. Use default name/logo. Post 1-2 pieces (text/audio/video). Link from Twitter/Instagram/YouTube.
2. **Gather Subscribers**: Promote via existing audience. Aim for weekly consistency (9 months free before paid viable).
3. **Monetize Boldly**: At 1K subs, enable paid (~$100K/yr at $10/mo). Subscribers expect value; don't fear asking.
4. **Leverage Network**:
   - Set 10 recommendations (curated writers you admire).
   - Guest posts: Invite contributors.
   - Communities: Pilot chat/pub spaces.
5. **Scale**: Rotate recommendations received; host meetups; build contributor ecosystem (alleviate solo burden).
6. **Metrics**: Track open rates (stable post-recommendations), paid conversion. Expect 70% growth from recs.

**Example Success Path** (Lenny's Newsletter):
- Week 1: Default setup, weekly free posts.
- Month 9: Launch paid (1K subs → $100K).
- Post-recs: Hockey-stick growth (70% from feature).

**Pitfalls to Avoid**: Overthink frequency/breaks; assume "too late" (markets huge); close optionality early.

## Workflow 2: Implement Recommendations-Like Growth Feature
Replicate Substack's viral loop (millions of subs, 1/3 new subs network-driven).

1. **Observe Organic Behavior**: Track cross-discovery (e.g., comments → profiles, guest posts).
2. **Design Writer-Controlled**: Writers pick 10 recs. Show in subscribe flow: "Writer X recommends these."
3. **Build Pilot**:
   - Mockup for 10 writers.
   - Integrate: Post-subscribe screen/email.
   - Viral: Email rec'd writers ("X sends you Y readers").
4. **Metrics Check**: Subs generated, intent (open rates stable), virality.
5. **Iterate**: Expand to long-term readers (e.g., email digests); avoid algo (breaks control).
6. **Pseudocode** (for platforms):
   ```
   on_subscribe(user, writer):
     recs = writer.recommendations[:10]
     show_screen("Writer recommends: " + recs)
     for rec in recs:
       email(rec.owner, "Gained Z from Writer")
       track_sub(rec)
   ```

**Impact Example**: 1/10 paid subs from network; tens of thousands writers benefit.

## Workflow 3: Structure Small Product Team (10-20 People)
For founder-led high-growth startups.

1. **Assess Phase**: Tool → Network? Customer-focused teams.
2. **Core Structure**:
   | Team | Focus | Members |
   |------|--------|---------|
   | Writers/Creators | Tools for creation/monetization | 1 PM, Eng Mgr, Designer, Engs |
   | Readers | Discovery/experience | Same |
   | Growth | Network loops, acquisition | Same |
   | Systems | Infra/scaling | Engs only |
3. **Founder Alignment**:
   - Weekly 1:1 (start/end week): Big problems, vision sync.
   - Facilitate: Share founder context with teams; model vision.
   - Build Trust: Reps → autonomy; catch up on 5x thinking time.
4. **Evolve**: Add teams as needed; reorg rare (customer missions timeless). Improve weekly (processes obsolete fast).
5. **Hiring Signal**: Grit/endurance for chaos; tailor interviews to background.

**Transition Tip**: From 0 PMs → 4 PMs + HoP; full-stack teams.

## Workflow 4: Launch Features Responsibly
1. **Principle Check**: Enhances control?
2. **Pilot**: Invite 10-100 (Product Lab); feedback → ship day-1 polish.
3. **Rollout**: Optional opt-in; monitor second-order (e.g., no low-intent flood).
4. **Example**: Recommendations – Skepticism (many steps) → Beta → Viral takeoff.

## When to Reference Examples
- Growth stats: 1/3 new subs network; recs = millions.
- Books: "The Timeless Way of Building" (Christopher Alexander) for space/incentive parallels.
- Substacks: MartyrMade, House of Strauss (niche → true fans).

Use high freedom for custom advice; low for exact replication (e.g., recs flow). Ignore noise (press); ship relentlessly.
