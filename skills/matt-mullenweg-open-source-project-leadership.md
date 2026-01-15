---
name: open-source-project-leadership
description: Workflows and expertise for leading open source projects like WordPress: trademark protection against abuse, community building as a movement, benevolent governance, commercial/nonprofit integration (Automattic model), crisis response to disputes/lawsuits/PR attacks. Use when users ask about managing OSS projects, handling trademark/hosting conflicts (e.g., WP Engine-style), scaling ecosystems (plugins/themes), contributor onboarding, forking for security, or defending open source ideals against "bullies" (PE firms, fake OSS).
---

# Open Source Project Leadership

Specialized skill drawn from Matt Mullenweg's 20+ years leading WordPress (40% of web), Automattic ($500M ARR, 1700 people in 90 countries), and open source advocacy. Focus: Protect GPL freedoms (use, study, modify, redistribute virally), build movements, integrate commercial sustainability.

## Quick Start

1. **Assess query**: Is it governance, trademark dispute, community growth, crisis, or business model? Route to relevant workflow.
2. **Apply principles**: Prioritize user freedom, meritocracy, long-term vision over short-term popularity.
3. **Output**: Step-by-step plan + examples/templates. Reference WP Engine case for disputes.

## Core Principles

- **GPL Freedoms**: Enforce viral sharing; call out "fake open source" (e.g., Llama's MAU limits).
- **Build a Movement**: Give philosophy (e.g., "Code is poetry"), fun (jazz-named releases), incentives (plugin ecosystem > core revenue).
- **Benevolent Dictator**: Retain final say for vision (e.g., Gutenberg despite backlash); meritocracy for commits.
- **Tripartite Structure**: Nonprofit foundation owns TM (licenses non-commercial), personal/org runs code/community, commercial entity (e.g., Automattic) sub-licenses/sells services.
- **Stand Up to Bullies**: Public talks (WordCamp), long-form defense (podcasts/blogs), track metrics (migrations, commits).

## Workflow 1: Trademark Protection (WP Engine Case)

Use when hosts misuse TM (e.g., imply official, disable features like revisions for cost).

1. **Monitor/Diagnose**: Survey users (20-40% confuse host with project?); check logo use, feature dilution.
2. **Private Negotiate**: Email/call for license; propose term sheets (e.g., no TM confusion, contribute back). Track good faith (e.g., exec job talks = stalling?).
3. **Escalate if Failed**: Public presentation (WordCamp: ban sponsorship, explain PE harms). Prepare for lawsuit/PR smear.
4. **Defend/Enforce**:
   - Block directory access (plugins/themes).
   - Fork critical plugins for security (e.g., ACF → Secure Custom Fields; fix vulns, relist separately).
   - Track exodus (e.g., wordpressenginetracker.com: 45K sites left).
5. **Resolve**: Settle via license; restore access post-compliance.

**Example (WP Engine)**: 2019 PE buyout → TM confusion + feature cuts → 18mo negotiation → WordCamp talk → Lawsuit → Community support + metrics show health.

**Template: TM Cease Demand Email**
```
Subject: WordPress Trademark License Request

Hi [Exec],

We've noted [specific misuse: logo on "WordPress" product, confusion in surveys].

Request: Sign license agreeing to [no confusion, feature parity, contributions].

Otherwise, enforce via [directory block, public notice].

Discuss? [Call link]
```

## Workflow 2: Community Building

Scale to millions (WordPress: 60K plugins/themes).

1. **Onboard Contributors**: make.[project].org → Teams (core, design, accessibility, events, support, docs, translation).
2. **Incentivize Ecosystem**: Open plugin/theme dirs (moat: ecosystem > core); no rug-pulls (fork-proof).
3. **Events/Engage**: WordCamps, town halls, office hours, Q&A (hundreds done).
4. **Philosophy/Vibes**: Taglines ("Code is poetry"), naming (jazz artists), barbell philanthropy (fundamentals + arts).
5. **Measure**: Commits, plugin updates, installs (post-drama: healthy/growing).

**Talent Match**: "Whatever your skill: code/support/events/translate → [team link]."

**Example**: Gutenberg (block editor): Pushed despite fork (ClassicPress); 200+ releases → collaboration (P2P real-time editing).

## Workflow 3: Governance Decisions

Avoid committees (no successful large OSS via vote).

1. **Hierarchy**: Meritocracy → commit access → release leads → benevolent dictator (final vision).
2. **Vision Calls**: Long bets (e.g., Gutenberg: "Sucks first 3-4yrs"); announce unpopular changes.
3. **Checks**: Community fork/exit; core stays (98% developers post-drama).
4. **Succession**: Pass to steward, not board.

**Decision Tree**:
- Popular? Delegate.
- Unpopular/visionary? Leader decides + iterate.

## Workflow 4: Crisis/PR Response (Devil Horns Backlash)

1-4% hate → 52% on Twitter (outrage amp).
1. **Ignore Short-Form**: No Twitter/Reddit fights (downvotes hide facts).
2. **Long-Form Defense**: Podcasts/blogs/town halls; facts + nuance.
3. **Metrics Over Noise**: Commits/downloads up; core/international support.
4. **Sentiment Analysis**: Check platforms (LinkedIn/FB: 8% negative vs Twitter 52%).
5. **Engage Faithful**: Slack/community; Q&A at events.

**Template: Crisis Blog Post**
```
Title: Standing Up for [Project]

Facts: [TM misuse, stalled talks].
Actions: [Public talk, fork].
Health: [Metrics: commits +20%].
Ask: Join contribute at [link].
```

## Workflow 5: Commercial Integration/Acquisitions

Automattic: OSS + services (Jetpack, Akismet) + acquisitions.

1. **Model**: Foundation TM → commercial licenses (WordPress.com, sub-license hosts).
2. **Acquire**: Stewards (Tumblr $3M turnaround: migrate to WP backend); accelerate winners (WooCommerce → 50% revenue).
3. **Distributed**: Global salaries, async from day 1.
4. **Criteria**: OSS-aligned, talented teams, profitability path (no ad-driven social).

**Example (Tumblr)**: Yahoo/Verizon neglect → Buy liabilities/team → 85% team replace → WP migration (500M sites).

## Advanced: AI/Open Source

- Train on OSS (safest/legal).
- Auto-scan plugins (60K+ → vulns).
- Agents build on OSS (install WP + customize).

For variants (small project? Skip tripartite), adapt steps. Reference full transcript for cases.
