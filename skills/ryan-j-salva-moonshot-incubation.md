---
name: moonshot-incubation
description: Guide for incubating, transitioning from R&D, and scaling moonshot products (horizon 2/3 innovative bets like GitHub Copilot) in large organizations. Covers horizons framework, R&D workflows (e.g., GitHub Next), prototype-to-product transitions, resource allocation (5-10% bold bets), team knowledge transfer, AI ethics (pair programmer framing), and community dialogue. Use when users ask to: (1) Plan/launch moonshots or AI products in big companies, (2) Structure R&D teams or transitions, (3) Allocate resources across horizons, (4) Address AI scaling/ethical challenges, (5) Apply Copilot incubation lessons.
---

# Moonshot Incubation Skill

Use this skill to guide incubation and scaling of high-ambiguity, innovative products (e.g., AI tools like GitHub Copilot) in large orgs. Draw from GitHub's process: GitHub Next (R&D) -> prototypes -> technical preview -> EPD (Engineering/Product/Design) squads.

Follow these workflows step-by-step, adapting to context. Prioritize experimentation space, customer signal, and smooth transitions.

## 1. Define Horizons and Allocate Resources

Classify projects by ambiguity/confidence (not strict dates):
- **Horizon 1**: Low ambiguity, next 1 year (incremental improvements, operations).
- **Horizon 2**: Medium, next 3 years (emerging bets).
- **Horizon 3**: High, next 5 years (moonshots).

**Resource Allocation Template** (for teams >10; adjust for startups):
| Category | % Capacity | Focus |
|----------|------------|-------|
| Bold Bets (H2/H3) | 5-10% | Experiments, moonshots (ring-fence R&D team like GitHub Next). |
| Operations | 25-30% | Uptime, security, support for in-market products. |
| Incremental (H1) | 60% | Iterative roadmap delivery. |

Action: Audit current portfolio. Reserve H2/H3 capacity explicitly. Hire smart, creative people for R&D; give space without ops constraints (security/privacy optional initially).

## 2. Incubation Workflow

Run this multi-step process for moonshots:

1. **Ideation/Research**: Partner (e.g., OpenAI for Copilot). Harvest data ethically (e.g., public repos). Train/test models; experiment UX (e.g., inline autocomplete vs. panels).
2. **Prototype**: Build MVP. Optimize params (e.g., 200ms latency for flow). Prompt craft for quality.
3. **Market Test**: Show prototypes to representative customers. Seek "magical" signal (e.g., mind-blown feedback).
4. **Technical Preview**: Invite 10k-100k users. Monitor metrics (acceptance rate, lines written: 30-40% for Python). Collect tweets/Hacker News feedback.
5. **Validate Scale**: If signal strong, transition (see below). Address challenges: hardware (GPUs), supply chains.

Example: Copilot started as OpenAI data harvest -> Arctic Code Vault snapshot -> CodeX model -> inline gray-text UX (14-16 months to preview).

## 3. R&D to Product Transition Checklist

Transition when prototype shows customer problem-solution fit. Avoid calendar-based; ensure expertise continuity.

- [ ] Form EPD squad: Temporarily move 1-2 researchers to seed team.
- [ ] Knowledge Transfer: Researchers train hires (e.g., service maintenance, fundamentals).
- [ ] Hire Insulation: Build team around researchers (mix innovators + operators).
- [ ] Ownership Shift: Product team controls roadmap/innovation (not R&D).
- [ ] Cultural Ramp: Introduce ops processes (e.g., security, tests); manage researcher discomfort.
- [ ] Researcher Exit: Only after replacements onboarded/expertise transferred.
- [ ] General Availability: Launch post-preview; iterate on feedback.

Copilot Example: Next team -> EPD squads; researchers returned after ~1.5 years.

## 4. AI-Specific Ethics and Scaling Workflow

Frame AI as "pair programmer": Helpful, non-distracting (no politics/slang/offense).

1. **Risk Assessment**: Involve legal/privacy/security. Check: model poisoning, security/bugs, offensive output.
2. **Filtering**: Start blocklists (words/contexts); evolve to AI sentiment models (e.g., Azure Responsible AI).
3. **Transparency**: Emphasize augmentation (not replacement). Keep human oversight, tests, analysis tools.
4. **Community Dialogue**: Scale product team for feedback (e.g., public code training concerns). Respond skeptically/healthy.
5. **Metrics**: Track acceptance (20-40% by language), latency (~200ms).

Copilot Example: Blocklists -> sentiment AI; heavy PM time on ethics/community vs. engineering.

## 5. Common Pitfalls and Best Practices

- **Pitfalls**: Outsourcing innovation to R&D; premature ops on experiments; no continuity in transitions.
- **Practices**: Base moves on signal/confidence. Product team owns post-transition. For AI: Dialogue > engineering at scale.
- **Adapt for Size**: Startups: All-in on one bet. Large orgs: Ring-fenced R&D.

## Examples

See [references/copilot-case.md](references/copilot-case.md) for full Copilot timeline/workflow application.

Apply iteratively: Start with user query, map to workflow, output plan/checklist.
