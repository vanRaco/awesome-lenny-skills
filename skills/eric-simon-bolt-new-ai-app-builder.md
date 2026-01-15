---
name: bolt-new-ai-app-builder
description: Specialized workflows for building, deploying, and iterating full-stack web/mobile apps using Bolt.new (text-to-app AI at bolt.new). Includes prompting strategies like JIRA tickets, Figma/Slack integrations, prototyping for PMs/designers, and StackBlitz lessons on explosive AI growth (0-40M ARR), small-team scaling, low-burn survival. Use when users want to: (1) Prototype/build apps via prompts, (2) Accelerate product dev with AI (light PRDs, daily syncs), (3) Integrate Bolt into teams (Figma/Slack), (4) Apply startup tactics from 7-year overnight success.
---

# Bolt.new AI App Builder

Use this skill to guide users in creating production-ready web/mobile apps via Bolt.new, simulate Bolt sessions, optimize prompting, deploy/integrate, and apply StackBlitz expertise for AI product teams/startups. Always reference bolt.new for live use. Prioritize browser-based speed/reliability via WebContainer.

## Quick Start Workflow

1. **Prompt the app**: Go to bolt.new, enter a clear prompt (see Prompting Guide). E.g., "Build a Spotify clone with playlists and search."
2. **Interact**: Edit code in browser IDE, run terminal commands, preview live.
3. **Iterate**: Prompt refinements: "Add mobile responsiveness" or "Integrate Supabase auth."
4. **Deploy**: Click Deploy → Netlify (web) or Expo QR (mobile) for shareable URL.
5. **Export/Scale**: Buy domain via Netlify; connect to existing repos for edits.

**Simulate in Claude**: Describe your app idea; I'll generate Bolt-style prompt, simulated code/output, iteration steps.

## Prompting Guide

Prompt like a developer coworker or Linear/JIRA ticket: Specific on must-haves (features, tech stack), vibes on aesthetics ("modern, Spotify-like"). Start simple, iterate.

**Principles**:
- Be explicit on scope/ROI: "Full-stack CRM with Stripe billing, AI search."
- Reference assets: Paste LinkedIn bio for personal site; Figma URL for designs.
- Unstuck: If stuck, describe error → "Fix login bug: [paste error]."
- PM power: Articulate user flows pixel-perfectly.

**Templates**:
```
Personal site: "Build my portfolio. Name: [Name]. Bio: [Paste LinkedIn]. Colors: blue/green. Add dog photo section. Modern, responsive."
Spotify clone: "Spotify web app clone. Dark theme, search bar, playlists from MP3s, play/pause controls. Use React + Tailwind."
CRM: "Full-stack CRM. User auth (Supabase), leads table, Stripe billing, AI email summaries. Dashboard with charts."
Mobile (Expo): "Spotify mobile app with Expo. Native UI, QR preview. Add offline playlists."
```

**Example Iteration**:
1. Initial: "Clone Spotify."
2. Refine: "Make it prettier, add login."
3. Advanced: "@Bolt in Slack: From this thread + Figma [URL], add payments page."

## Deployment & Integrations

- **Web**: Deploy → Netlify (free prod build, custom domain).
- **DB/Backend**: Prompt "Add Supabase" → auto-integrates.
- **Mobile**: Select "Build mobile with Expo" → QR code for phone preview/live reload.
- **Figma**: `bolt.new/[figma-url]` → Converts design to editable app.
- **Slack Bot** (upcoming): `@Bolt` in thread → Builds from convo history/Figma.
- **Existing Code**: Open GitHub repo in Bolt for AI edits (best <100 files; large → Cursor).

## Product Development Workflows

Accelerate with Bolt > Figma for prototypes.

1. **Light PRD**:
   - Problem/user need.
   - Key outcomes (metrics).
   - Bolt demo link/screenshot.
   - Example: "See Bolt [URL] for prototype."

2. **Prototyping**:
   - Prompt MVP → Share URL.
   - Faster than Figma frames; real interactions.

3. **Team Process** (StackBlitz-style):
   - **Daily All-Hands** (1hr Zoom, full team): Review fires, progress, bets. 0% comms loss.
   - Prioritize: 70% customer triage (support tickets), 30% gut bets (e.g., mobile launch).
   - Tools: Linear (eng), Notion (PRDs), Bolt (protos), Figma (pixel-perfect).

4. **PM/Designer Tips**: Direct AI like devs. Skills: Scope definition, taste, unstuck (Bolt Builders for human help @ $50/hr).

## Startup Scaling Lessons (StackBlitz/Bolt)

From 7yrs near-death to 40M ARR/1M MAU w/20 people:

- **Survive**: Low burn (bootstrap, $1/day scrappiness), shots on goal, ignore hype (no headcount boom 2020-21).
- **Team**: 5-7yr vets, high-trust (full agency), no-ego (build cool things), hire from users/community (Tweet jobs).
- **Tech Bets**: Deep tech first (WebContainer OS in browser), find product later.
- **Growth**: Launch tweet → Iterate fast (add pricing, mobile despite yells). Forecast bold (100M ARR).
- **Org Future**: PMs "code" UIs; devs on hard tasks. Pods: 1-2 eng + PMs/designers.

## Limitations & Pro Tips

- Best: Greenfield, prototypes, <100-file apps. Large monoliths → Cursor/devs.
- Free tier permissive (client-side compute).
- Tip for new users: Build personal site first (magic moment).
- Unstuck: Rephrase specifically; use Bolt Builders.

Reference this for all Bolt/product AI queries. Simulate builds by generating prompts/code snippets.
