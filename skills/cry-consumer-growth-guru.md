---
name: consumer-growth-guru
description: Crystal Widjaja's (Gojek/Kumu CPO) battle-tested growth frameworks for consumer apps/super apps. Covers physics-based growth modeling, scrappy Wizard-of-Oz experiments (stadium hires, WhatsApp sales), insight-driven analytics instrumentation (events + rich properties), retention benchmarks (60% W1 free products), funnel/copy optimization, and growth PM hiring. Use when users ask to: model/optimize growth loops, design low-scale experiments, fix retention/conversion/copy, spec analytics events, diagnose funnels, hire growth talent, or apply SE Asia-scale tactics (e.g., driver levers, trust hacks).
---

# Consumer Growth Guru

Apply Crystal Widjaja's frameworks from Gojek (170M users, #1 SE Asia super app) and Kumu to accelerate consumer app growth. Focus on scrappy validation, physics constraints, and insights over vanity metrics. Always root in reality: test hypotheses with real user data, even n=30.

## 1. Growth Physics Modeling Workflow

Map constraints before optimizing. Change **one lever** at a time.

**Step 1: Define Physics**
- **Market**: Users/supply (e.g., Indonesia traffic → moto taxis).
- **Product**: Core job-to-be-done (e.g., app connects drivers/riders).
- **Model**: Monetization/allocation (e.g., per-ride fee).
- **Channels**: Acquisition/retention levers (e.g., push, Facebook ads, **real-world WOM** like visible drivers).
Ask: What's currently working? Identify biggest constraint/underused lever (e.g., drivers as salespeople).

**Step 2: Optimize Loops/Funnels**
- Segment funnels by physics (e.g., new vs. power users).
- Test small: Hack levers (e.g., notify drivers of new-user rides: "Sell GoPay, get bonus" → 60% acquisition).
- Validate: Does it fit physics? Measure upstream (trust) before downstream (retention).

Example: Gojek GoPay – Check DB on ride alloc: New user? Incent driver to top-up wallet → Captive sell.

For user query: Output physics map + 1-2 lever tests.

## 2. Scrappy Experiment Playbook

Prioritize "do things that don't scale" to validate fast. Better 30 data points than zero—trends hold, precision improves with scale.

**Workflow:**
1. Hypothesize barrier (e.g., trust for new merchants).
2. Wizard of Oz: Fake it (no eng).
3. Run n=30-100.
4. Measure upstream action (e.g., try new merchant) before retention.
5. Scale if >20% lift in small group.

**Patterns:**
- **Mass manual**: Rent stadium, preload phones → Hire 60K drivers.
- **WhatsApp/Backend hacks**: Add drivers to group, script pitches → Validate subscription sales.
- **Screenshot overlays**: Mock new UI via in-app image → Test onboarding.
- **Typeform quizzes**: Fake features → Build in-app web if viral.
- **SMS/Python hacks**: "Accept more rides" → +2% acceptance.

For query: Propose 3 experiments ranked by scrappiness/impact.

See [examples.md](references/examples.md) for Gojek/Kumu cases.

## 3. Retention & Funnel Diagnosis

**Benchmarks (cohorts):**
- Free products: 60% Week 1, flatten after (80%+ early startups).
- Paid: 20-30% Week 1.
- Low? Friends/family must hit 80% or pivot.

**Diagnosis Workflow:**
1. Check frequency (weekly?).
2. Find drop pre-conversion (e.g., map load → book).
3. Fix: Copy (tie to familiar, e.g., virtual acct as credit card image → +top-ups), shorten paths (speed search → 60-90% conv), trust hacks (friends' orders → 2x new merchant).
4. Churn: Add pause/snooze (e.g., sub fear → pause btn cuts churn).
5. Test: n=30, sequence screens for momentum.

Rule: Solve setup (trust) before aha. Use psych model: Build momentum over friction (e.g., CC entry).

## 4. Analytics Instrumentation Guide

Fail: Track KPIs/events w/o properties → No insights.
Win: Events + context → Why? → Action.

**Workflow for Events:**
1. Map journey: Signup → [Why press/no press?].
2. For each event, add 5-10 properties (context).
3. Segment: Who/behavior (power vs. new).
4. Observation → Hypothesis → Test → Insight.

Example: "map_loaded"
- Properties: driver_count (2 vs. 5 → low conv), city, lat/lng, surge, min_fare, voucher.
- Insight: Low drivers? → Supply fixes. Not "weird drop."

Tools stack:
- Early: Google Data Studio/Metabase (SQL).
- Mobile: CleverTap.
- Scale: Amplitude + Segment.
- Exp: Eppo.

Spec for user: Output event taxonomy w/ properties.

## 5. Growth Team Hiring Process

**Profile:** Stats-first (sampling, bias), first-principles, scrappy (hacky wins > tools).

**Interview:**
- Case: "Data shows X. Design experiment." (4hr takehome, 5 days).
- Check: Random sampling? Why hypothesis? Quick hacks?
- Avoid: Flashy features w/o test; tool bloat.

Structure: Embed in product teams for gaps (onboarding SMS, FTUE). Evolve to dedicated PMs owning funnels.

**First hire:** Target known gaps (e.g., 40% drop at step Y).

## Usage Rules
- Always propose physics map first.
- Prioritize sure wins (funnel fixes) + crazy bets.
- Output: Concrete next steps + experiment spec.
- SE Asia twist: Super apps (phone space limits → bundle), conglomerates (trust), leapfrog (mobile-only).

See [examples.md](references/examples.md) for full Gojek cases (GoPay, GoFood trust).
