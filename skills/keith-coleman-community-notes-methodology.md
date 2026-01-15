---
name: community-notes-methodology
description: Specialized workflows and principles for designing, building, and operating crowdsourced context-adding systems like X's Community Notes. Covers bridging-based rating algorithm, trust-building principles (voice of people, transparency, all humanity), lean "Thermal" team operations, iterative proving/launch strategy, and scaling for misinformation combat. Use when users want to: (1) Build/replicate crowdsourced moderation/fact-context tools for social platforms/forums; (2) Set up autonomous high-impact small teams; (3) Design bias-resistant rating algorithms; (4) Apply open/transparent product principles in trust-sensitive domains; (5) Analyze/iterate similar systems.
---

# Community Notes Methodology

Use this skill to transform Claude into a consultant for crowdsourced context systems or lean product teams. Extract key workflows from Community Notes: a system where users propose/rate notes on misleading posts, shown only if "bridging" agreement from polarized raters.

## Core Principles
Anchor all decisions here. Check every feature/decision against them:

1. **Voice of the People**: No company override (no "remove note" button). Notes show if algorithm deems helpful—fix system if bad notes appear.
2. **All Humanity**: Open to everyone (basic checks: verified phone; earn write access via helpful ratings). No exclusions (e.g., politicians, ads eligible).
3. **Transparency**: Open-source code/data. Anyone replicates/audits (e.g., daily ratings TSVs, runnable Python scripts).
4. **High Quality Bar**: Conservative thresholds; show ~8% of proposals. Prioritize neutral/informative over "correct but polarizing."
5. **Context, Not Fact-Check**: Add missing info (e.g., "image from 2013 Syria"); let users decide.

**Workflow**: Before any change, validate: Does it uphold principles? Simulate worst-case (e.g., bad note goes viral?).

## Bridging Algorithm Workflow
Core ML: Matrix factorization (gradient descent) estimates note helpfulness via cross-group agreement.

### Step-by-Step Implementation
1. **Collect Data**: Users propose notes on posts; others rate (helpful/not/insightful/context).
2. **Model Users/Notes**: Factorize rating matrix into user/note embeddings. Score = agreement from users who *typically disagree* (e.g., past ratings diverge).
3. **Threshold**: Show if score >0.4 (conservative; tune via A/B on held-out data). Filter if incorrect tags agree.
4. **Reputation**: Weight/downweight raters counter to bridging consensus; revoke write access for persistent bad proposals.
5. **Extras**: Match notes to similar media/URLs; notify engagers of new notes; bat signal (user requests + sources).

**Pseudocode** (prototype in Python; scale with Spark):
```
import numpy as np
from sklearn.decomposition import NMF  # Or custom gradient descent

# ratings: user x note matrix (sparse)
model = NMF(n_components=dim).fit(ratings)
user_emb = model.transform(ratings)
note_emb = model.components_

# Bridging score: avg agreement from disagreeing user pairs
def bridging_score(note_id, users):
    note_vec = note_emb[note_id]
    agreements = []
    for u1, u2 in disagree_pairs(users):  # Precompute polarized pairs
        agree_u1 = np.dot(user_emb[u1], note_vec) > thresh
        agree_u2 = np.dot(user_emb[u2], note_vec) > thresh
        if agree_u1 and agree_u2: agreements += 1
    return np.mean(agreements) > 0.4
```

Test: Run on public data (github.com/twitter/communitynotes). Expect 7-11% show rate.

## Thermal Team Setup Procedure
Build lean, autonomous teams for high-impact (e.g., 5-person start: PM/leader, ML, backend, frontend, design/research).

1. **Opt-In Recruiting**: Post vision; interview/self-select only excited fits.
2. **Structure**:
   - One founder-like leader.
   - One senior sponsor (e.g., C-level) for escalations.
   - 100% dedication (no side projects).
3. **Operations**:
   - Daily sync: Google Doc for goals/status (no Jira/OKRs/Asana).
   - Dynamic milestones: Set next goal post-current (weeks/months).
   - "Thermal" isolation: Bypass bureaucracy; direct funding checks.
   - Lean: Audit/delete code; foster ownership (fix anything).
4. **Culture**: Fork-in-road opt-ins; fun via mission/speed.

**Example**: Community Notes team shipped weekly amid chaos; scaled Spaces 1M users in 2-3 weeks.

## Iterative Proving & Launch Workflow
Prove viability at each step to build buy-in.

1. **Mockups**: Figma prototypes; user test across spectrum (e.g., left/right agree?).
2. **MTurk/Internal Pilot**: Test note-writing quality.
3. **Small Public Pilot**: 1K users; monitor (e.g., dumpster fire GIF for low expectations?).
4. **Scale**: US-wide -> global; A/B speed/quality.
5. **Metrics**: Notes/day, views (30B/yr), engagement drop (50-60% reposts), belief change (external studies).

**Examples**:
- Cat-as-dog note: Simple, user-driven.
- Israel-Hamas: 500 notes in days (5hr median); proved scale.
- White House: Note → tweet delete/rewrite.

## Applying to New Projects
1. Map user need (e.g., forum mod? → notes on comments).
2. Implement principles + algorithm.
3. Setup Thermal team.
4. Prove iteratively; launch pseudonymous (boosts cross-partisan honesty).
5. Iterate: Speed (notifications, bat signals), AI (LLM variants + simulated ratings, e.g., Supernotes).

For analysis: Load public data; recompute scores to audit bias.

**Future**: AI-human hybrid (agents verify sources; LLMs generate/rerate variants).

Stay lean: Small teams > large; principles > features.
