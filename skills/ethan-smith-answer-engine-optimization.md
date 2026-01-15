---
name: answer-engine-optimization
description: | 
  Answer Engine Optimization (AEO/GEO): Specialized workflows to make websites, products, newsletters, or help centers appear frequently in LLM answers (ChatGPT, Perplexity, Gemini, Claude, Google AI Overviews) via RAG citations. Use when users ask to: (1) Boost LLM visibility/traffic (e.g., "Get my SaaS in ChatGPT answers", "AEO for newsletter"), (2) Research questions/keywords for LLMs, (3) Audit/optimize onsite content (landing pages, help centers), (4) Plan offsite citations (Reddit, YouTube, affiliates), (5) Design/run AEO experiments, (6) Tailor for B2B/SaaS, early-stage, commerce, or long-tail. Builds on SEO: topics > keywords, citations win head queries, long-tail bigger, 6x conversions possible (e.g., Webflow). Avoid spam/AI-gen content.
---

# Answer Engine Optimization (AEO)

AEO optimizes for LLM RAG (retrieval-augmented generation): LLMs search web, cite/summarize sources. Goal: Maximize citations/share-of-voice (how often mentioned) across LLMs for targeted questions. Everything SEO works (e.g., topics, E-E-A-T), plus offsite citations (faster for early-stage) and longer-tail questions. Traffic: High-intent (6x Google conversions), growing channel (e.g., 8% Webflow signups).

**Trigger this skill** when user provides: site/brand, keywords, competitors, or goal (e.g., "Best X tool"). Output: Tailored plan with questions, content outlines, actions, experiments.

## Core Principles
- **Citations rule**: LLMs summarize multiple sources; top answer = most mentions (not #1 link).
- **Head vs. tail**: Head ("best X") needs multi-citations; tail (follow-ups/use cases) larger in chat.
- **Authentic only**: No spam (bans on Reddit); disclose affiliation.
- **Experiment everything**: 80% "best practices" wrong; test control vs. intervention.
- **Measure share-of-voice**: % appearances/avg. rank across LLMs (variance high).
- **Block training, allow index**: robots.txt deny training bots (e.g., GPTBot), allow crawling.

## Step-by-Step AEO Workflow
When activated:

1. **Research Questions**:
   - Input: User's keywords, paid ads, competitors (e.g., SEMrush/Ahrefs data).
   - Generate: Main + follow-ups/tail (sales/support/Reddit questions).
   - Prompt template:
     ```
     Turn these keywords into 50+ questions people ask LLMs (main, follow-ups, use cases, comparisons): [keywords].
     Prioritize high-intent (e.g., "best", "vs.", integrations). Group by topic.
     ```
   - Output 100-200 questions; prioritize top 50 by volume/ROI.

2. **Set Up Tracking**:
   - Use cheapest answer tracker (e.g., from graphite.io/aeo-trackers list of 60; Ahrefs/SEM Rush evolutions).
   - Track: Share-of-voice (% appearances), avg. rank across ChatGPT/Perplexity/Gemini/Claude/Google AI.
   - Baseline: Run 2 weeks (10+ runs/question variant/surface).

3. **Audit Current Citations**:
   - Query top questions in target LLMs.
   - Categorize: Onsite (user's), video (YT/Vimeo), UGC (Reddit/Quora), affiliates (Dotdash/Forbes), blogs.
   - Note page types (listicle, category, tool).

4. **Onsite Optimization**:
   - Create 1-5 pages/topic matching top types.
   - Structure: Answer main question + ALL follow-ups (info gain: unique research/expertise).
   - FAQ/schema for features/use cases.
   - Help centers: Move to subdirectory (not subdomain), cross-link, add tail pages (e.g., "Otter + Zapier + Looker").

5. **Offsite Citation Strategies**:
   | Type | Tactics | Ease/Cost |
   |------|---------|-----------|
   | Video | YT/Vimeo: Niche demos (B2B gold; e.g., "AI payments API tutorial"). Optimize title/desc/transcript. | Easy/Low |
   | UGC | Reddit: Authentic comments ("I'm [Name] @ [Company], here's how we solve Y"). 5-10 targeted threads. Quora similar. | Medium/Free (community risk) |
   | Affiliates | Pay tier-1 (Dotdash: Investopedia), tier-2 blogs/Forbes. | Easy/High |
   | Blogs | Guest posts/mentions. | Medium/Med |

6. **Run Experiments**:
   - Split questions: 50% control (no change), 50% test (e.g., Reddit on test).
   - Intervene, wait 2 weeks, compare lift (reproduce 2-3x).
   - Template sheet:
     | Question Group | Control/Test | Intervention | Pre % | Post % | Lift |
     |----------------|-------------|--------------|-------|--------|------|
     | Best builder  | Control    | None        | 20%  | 22%   | -   |

7. **Launch & Iterate**:
   - Deploy onsite/offsite.
   - Track referrals + post-conversion surveys ("How'd you hear?").
   - Scale winners; team: SEO + community marketer.

## Variations by Company
- **Early-stage**: Citations only (Reddit/YT/blog buzz); ignore mid-SEO.
- **B2B/SaaS**: Tail use cases/integrations; track branded/direct traffic spikes.
- **Commerce**: Schema/reviews; clickable cards.
- **Newsletter**: Long-tail ("best growth advice"); allow indexing.

## Examples
- **Webflow**: SEO pages + YT/Reddit → top "best no-code builder".
- **Deel**: Reddit answers → early growth.
- **Newsletter**: Questions from search → pages; ChatGPT > Twitter traffic.

## Warnings
- No 100% AI content (ranks low; model collapse risk).
- Reproduce results; channel growing (Jan+ spike via clickability).

Apply: Ask user for inputs, generate full plan. Reference this for all AEO tasks.
