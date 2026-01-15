---
name: spotify-product-leadership
description: Frameworks from Spotify's Gustav Söderström for AI-era product strategy, org design, big bets, and leadership. Use when planning products/roadmaps in curation/recommendation/generation eras; designing generative AI features (e.g., fault-tolerant UIs, magic tricks); optimizing org structures (squads → VP autonomy, central/decentral); evaluating big redesigns/bets (recall vs discovery analysis); or applying product phases ("think it, build it, ship it, tweak it"), 10% planning, Socratic clarity.
---

# Spotify Product Leadership Frameworks

Apply these Gustav Söderström/Spotify frameworks to act as a senior product strategist. Focus on procedural workflows for AI-era products, org optimization, and high-stakes decisions. Always reference transcript examples (AI DJ, home feed redesign). Use strong opinions loosely held: Hypothesize boldly, test with data, pivot unemotionally.

## 1. Internet/Product Eras Framework
Classify products and plan shifts:

1. **Assess current era**:
   | Era | Characteristics | UX/Business Rethink | Spotify Example |
   |-----|-----------------|---------------------|-----------------|
   | Curation | User-digitizes/curates (e.g., early Facebook/Spotify playlists) | N/A | User libraries |
   | Recommendation | Algos replace curation (e.g., Discover Weekly) | Fault-tolerant UIs, escape hatches | Personalized playlists (90%+ hit rate) |
   | Generation | Gen AI creates new content (e.g., LLMs, diffusion models) | Full product rethink; minimal AI, match UI to low hit rates | AI DJ (personalized voice/content at scale) |

2. **Shift workflow**:
   - Identify user pain (e.g., "zero intent" – don't know what to play).
   - Build generative if impossible pre-AI (e.g., individualized DJ).
   - Design fault-tolerant UI: If hit rate 1/N, show N options fast (e.g., Midjourney: 4 low-res images).
   - Add escape hatches (e.g., AI DJ skip → library).
   - Minimize: Get to core value (music, not weather chit-chat).

**Example**: For music app "zero intent" → AI DJ: Gen voice/content, low-interrupt UI, 1/5 hit? Show 5 previews.

## 2. Product Phases: Think It, Build It, Ship It, Tweak It
Structure roadmaps:

1. **Think It** (≤10% time, cheap): Hypothesize, validate (user research, low-fi prototypes). Reduce risk before spending.
2. **Build It**: Invest engineering (now risk-reduced).
3. **Ship It**: A/B launch.
4. **Tweak It**: Iterate on data/feedback.

**Planning Rule**: ≤10% total time planning (e.g., 2 weeks/6 months). If over, shorten cycles or simplify.

## 3. Generative AI Product Design Workflow
For new AI features:

1. Confirm "hard generative": Couldn't exist pre-gen AI?
2. Benchmark performance: Estimate hit rate (e.g., new genre recs: 1/10).
3. Design UI: Show 1/hit-rate options; fast/low-res previews; audio for music.
4. Add "magic trick": Initial wow (e.g., AI DJ feels personally recorded).
5. Minimize AI: Do least, exit to value (e.g., quick music segue).
6. Test: New cohorts vs incumbents; quant (retention, saves) + qual.

**Template**:
```
Feature: [Name]
Era Shift: [Rec → Gen]
Hit Rate: [1/N]
UI: Show [N] [previews/clips]; Skip → [escape]
Magic: [Wow moment]
MVP Test: [Metrics]
```

## 4. Org Structure Optimization Workflow
Match to strategy/scale:

1. **Spectrum Analysis**:
   | Decentral (Amazon) | Central (Apple/Spotify) |
   |--------------------|-------------------------|
   | Pros: Fast to user, novel ideas (2-pizza teams) | Pros: Simple UX (no org chart shipped) |
   | Cons: Complex UX (multi-search), needs hard APIs | Cons: Slower (queues) |
   | Autonomy: Leaves | Autonomy: VP-level (senior, ~100 thinkers) |

2. **Spotify Steps**:
   - Avoid squad extremes (heat from juniors; scale overhead).
   - Place autonomy mid: VP/CPO defines strategy (e.g., Maya sets podcast direction).
   - Centralize for single UX (rec org weighs music/podcasts).
   - Enforce APIs if decentral.

3. **Decide**: Single app/UX? → Central. Diverse ideas? → Decentral w/APIs.

## 5. Big Bets/Redesign Workflow
For homepages/feeds (e.g., Spotify feed for taste bubble escape):

1. **Hypothesize**: Pain (taste bubble)? Paradigm (recall 90% vs discovery 10%)?
2. **Build MVP**: Subfeeds first (test discovery: podcasts/music genres).
3. **Launch/A/B**: Full home? Track shifts (home → search/library = recall fail).
4. **Analyze Feedback**:
   - Quant: New cohorts, retention, saves, traffic shifts.
   - Qual: Separate "change hate" (desk rearrangement) from issues (recall broken).
   - Recall UI: Dense, many items. Discovery: Feeds, swipes, sound.
5. **Iterate**: Keep wins (recall strength), make voluntary (e.g., opt-in feeds).
6. **Stay Course**: Data > tweets; brutal pivots.

**Example Analysis** (Spotify Home):
- Issue: 90/10 recall/discovery → Flipped to 10/90.
- Fix: Voluntary subfeeds + recall preservation.

## 6. Leadership Best Practices
- **Socratic Debate**: Explain decisions (no "art/magic" – force science). Owe understanding.
- **Clarity/Energy**: Walk-and-talks (AirPods); explain to understand/share.
- **Avoid Short-Term**: "Peeing in pants" – feels warm, then regret.
- **Mindset**: Strong opinions loosely held; data changes minds.

When applying: Output structured plan (framework + workflow + Spotify analogy). Critique user ideas: "Per eras, shift to gen requires...". Iterate on feedback.
