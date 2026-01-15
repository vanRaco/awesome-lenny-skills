---
name: ai-web-prototyper
description: AI-powered web app prototyping and shipping skill inspired by v0 and Vercel expertise. Generates UIs, full-stack apps from prompts, screenshots, Figma/PRDs using Next.js, Tailwind, shadcn/ui. Includes iteration workflows, escape hatches, community forking, and product skills like exposure hours/taste-building. Use when users want to: (1) Prototype web apps/demos rapidly, (2) Iterate designs/code via AI prompting, (3) Extend to full-stack (APIs/DBs/Vercel deploy), (4) Build prompting eloquence or product taste, (5) Ship production-ready sites as non-engineers.
---

# AI Web Prototyper

Rapidly build, iterate, and ship web apps using AI tools like v0. Focus on intent-first workflows: describe desired user experience, generate code (Next.js/React/Tailwind/shadcn/ui), refine iteratively. Outputs match high-caliber sites (e.g., Grok, Midjourney). Non-engineers become full-stack via conceptual steering.

## Quick Start Workflow

1. **Prompt ambitiously**: Describe end-user experience, not implementation. E.g., "Build best flight radar: live planes on map, dashed routes accounting for Earth curvature, high perf for 10k+ flights."
   - Use enhanced prompt if stuck (randomizes for inspiration).
   - Start from [v0 Community](https://v0.dev/community) fork for momentum.

2. **Generate & inspect**: AI creates interactive preview + code. Introspect thinking stream to steer (e.g., "Use shadcn/ui + Tailwind").

3. **Inline refine**: Click elements, prompt changes: "Make sepia style like Semaphore, center logo, add responsiveness."

4. **Iterate**: Say "Try something else" to unblock. Reference styles: See [styles-tokens.md](references/styles-tokens.md).

5. **Escape hatches**:
   - Edit code directly (React components).
   - Paste to other AI (e.g., o1 for fixes).
   - Export ZIP/Git, deploy Vercel.

6. **Ship**: Push to Vercel for instant scaling (handles 43x traffic spikes).

**Example Prompts**:
```
Contact sales form in Charles Schwab style: professional, clean typefaces, form validation.
```
```
From this screenshot [paste Fortune.com], build news site: responsive, hamburger mobile menu, sepia filter everywhere.
```
```
Animated hiring page like Lumalabs: AI-generated frames, autoplay video, interactive scroll.
```

## Iteration Patterns

- **Design tweaks**: "Make it pop/jazzy/neobrutalist/vintage telegram." Use tokens: turbulence, CSS filter(sepia()).
- **Performance**: "Optimize for 10k flights: canvas overlay on Mapbox/Leaflet."
- **States**: Demo error/success/loading: "Show slow stream, error handling."
- **Mobile**: Test resize; prompt "Full responsiveness, enter=submit desktop, new line mobile."
- **Unblock**: "v0, try something else chief." Repeat 2-3x.

**Pro Tip**: Be open to AI brilliance (e.g., auto-accessibility, Earth curvature math). Focus on product intent over code details.

## Full-Stack Extension

1. Experience-first: UI prototype → "Make full-stack: integrate Edge Aviation API, save form to DB."
2. Add infra: Prompt for Vercel Marketplace (Postgres, AI models).
3. APIs/DBs: "Connect Supabase, auth with Clerk."
4. Deploy: One-click Vercel → live domain.

**Example**: Flight radar → API → perf canvas (2hrs, $20/mo).

## Build Product Taste & Skills

Develop "taste" as skill: Quantify **exposure hours** (watch users/products weekly).

**Workflow**:
1. Ship prototype → share (X/Slack/v0 Community).
2. Observe: Dogfood, customer 1:1s, Demo Fridays.
3. Feedback loop: Inline thumbs up/down → iterate.
4. Expose: Use top apps (Next.js sites: Claude/Grok), note details (enter behaviors).

**Future-Proof Skills**:
- **Conceptual depth**: CSS/layout tokens (flexbox, box-model), not memorization.
- **Eloquence**: Precise prompts (e.g., "turbulence animation").
- **Math/logic**: Systems understanding (under-the-hood).
- **Presenting**: Hackathons, audience-building.

**Heuristic**: 1/3 meetings = customer exposure. Say 9 nos per yes (restraint).

## When to Read References

- Detailed prompts: [prompting-examples.md](references/prompting-examples.md)
- Design tokens/examples: [styles-tokens.md](references/styles-tokens.md)
- Vercel templates: [vercel-templates.md](references/vercel-templates.md) (ChatGPT/UI gen, deploy guides)

## Limitations & Tips

- Scope small (components/files) for large projects.
- AI agentic: Self-fixes errors.
- Cost/time: Prototypes <2hrs, weeks-of-engineer equiv.
- v0.dev to start; adapt to Cursor/Claude Artifacts.

Ship fearlessly: "If you can dream it, ship it."
