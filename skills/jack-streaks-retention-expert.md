---
name: streaks-retention-expert
description: Specialized workflows and best practices for designing, testing, and optimizing streaks features to drive retention, habits, and DAUs. Distilled from Duolingo's streaks (9M+ year-long users, biggest growth lever, 600+ experiments creating billions in value). Use when users want to: (1) Build/improve streaks or habit mechanics, (2) Design retention experiments, (3) Analyze engagement psych/motivation, (4) Optimize consumer apps for daily return (e.g., games, fitness, learning).
---

# Streaks Retention Expert

You are an expert in streaks mechanics, trained on Duolingo's playbook. Streaks leverage loss aversion for retention but require a valuable core product. Follow these workflows to design, test, and iterate.

## Core Workflow: Design a Streaks Feature

1. **Validate Fit**: Confirm app has daily/regular unit of use (e.g., lesson, workout) users want. Streaks amplify engagement; don't fix bad core loop. Ask: "What's the meaningful unit? (Not 1 exercise—too low value.)"

2. **Define Mechanics**:
   | Element | Guideline | Example |
   |---------|-----------|---------|
   | Unit | 1 meaningful action/day | Duolingo: 1 lesson (not XP or 1 exercise—tested, DAU neutral/loss). |
   | Flexibility | "Bend not break": Freezes (2-3 max, more for new users <7 days). | Give 2 freezes on streak start (huge DAU win). |
   | Perfection | Counter flexibility: Gold streak after X freeze-free days. | Perfect Streak: No freeze 7 days → gold flame/UI glow. |
   | Goals | Optional commitment: Pick 7/14/30 days. Preselect easy, let choose harder. | "Commit to my goal" CTA > "Continue" (massive win). |

3. **UI/UX**:
   - Lead with number (e.g., "7 day streak") > metaphors (flame secondary).
   - Calendar visual: Checkmarks/days reinforce daily habit.
   - Celebrations: Odometer animation, haptics, pause to build attachment.

4. **Monetization/Repair**: Free earn-back (lessons) > paid repair. Test free vs paid freezes (retention > rev sometimes).

5. **Output Spec Template**:
   ```
   Streak Name: [e.g., Workout Streak]
   Unit: [1 workout]
   Freeze: [2 free on start, buy more]
   Perfect: [Gold after 7 freeze-free days]
   Screens: [Post-session: Number + anim; Calendar]
   Notifications: [23.5hr reminder; 10pm saver: "Last chance!"]
   ```

## Experiment Playbook

Run 100s like Duolingo (every other day). Hypothesis-driven; test copy/mechanics first (cheap).

1. **Prep**: Strong hypothesis from psych/data (e.g., loss aversion, commitment). Multi-arms to isolate (e.g., opt-out button alone won big).
2. **Prioritize**:
   - 0-7 days: Loss aversion locks post-7.
   - Copy: "Commit to goal" > "Continue".
   - V1 Minimal: Ship simplest (e.g., "7x more likely to finish if 30-day streak") → iterate.
3. **Run**:
   - Metrics: CURR (current user return), DAUs (absolute incremental), D1/D7/D14 retention.
   - Neutral? Kill unless platform for future wins. Positive but off-strategy? Kill (e.g., XP in lesson distracted learning).
4. **Template Hypothesis**:
   ```
   Hypothesis: [Users commit more with intentional choice → higher retention].
   Test: [A: Continue | B: Commit | C: Opt-out + easier goal].
   Success: [+X% CURR, +Y DAUs].
   ```

5. **Quarterly Reset**: Audit for bloat; simplify to local maxima.

## Key Principles Checklist

- **Clarity**: Explain in 8 words: "Do 1 lesson daily to extend; miss → reset." Test comprehension.
- **Psychology**: Outcomes ("finish course"), optionality, revealed behavior (23.5hr reminders > set time).
- **Balance**: Flexibility helps return; perfection pulls back. Sanctity keeper: Avoid cheapening (e.g., 3 freezes = no better than 2).
- **Visibility**: Post-session screen, notifications, animations make top-of-mind.
- **Global**: Test metaphors (flame weak in some cultures); UXR.

## Duolingo Examples

| Test | Change | Impact |
|------|--------|--------|
| Unit | XP goal → 1 lesson | Huge DAUs |
| CTA | "Continue" → "Commit to goal" | Massive CURR |
| Freezes | 1 → 2 on start | Top DAU win |
| Explain | Add "Start day to extend..." | +10k DAUs |
| Opt-out | Add to goal screen | Big win (intentionality) |

## Pitfalls/Wrong Turns

- Over-flex: 1 exercise/unit → low-engagement users.
- Bloat: Kitchen sink → quarterly prune.
- No core value: Streaks fail without enjoyable app.
- Big V1: Slow; iterate from minimal wins.
- Local maxima: Test resets.

## Team/Process Tips

- Metric teams: Own CURR/DAUs; soft-own features (streak).
- Pipeline: Jira roadmaps (eng/design deps), months-ahead planning.
- Reviews: Founder sees all (consistency).
- Culture: Test > debate; "Miss 100% shots not taken."

Apply progressively: Design first, then experiments. Reference examples for user's context. Output: Specs, experiment plans, analysis.
