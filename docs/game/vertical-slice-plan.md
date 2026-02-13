# DIVIDED BY ZERO — Vertical Slice Plan (Start Making It)

## Goal
Build a **30–40 minute playable vertical slice** proving the game loop:

1. Narrative investigation
2. Fast arena combat
3. Rage/overheat risk decisions
4. Identity-based social friction
5. Philosophical choice-driven dialogue

This slice covers the opening arc from **Rin's school exit** to **arrival in the city as Undefined Entry**.

---

## Slice Scope

### Included
- Intro cinematic + playable dialogue
- Apartment scene and calculator trigger (`0 ÷ 0`)
- Desert awakening sequence (short traversal, no platforming)
- City gate encounter with score verification
- First combat arena (security units)
- Capture outcome cutscene
- Teaser reveal of ∅ rescuers

### Excluded (for later episodes)
- Palace ruins infiltration
- x² sword acquisition
- Base massacre
- Execution massacre
- Pi confrontation

---

## Core Gameplay Loop (Slice)

1. **Talk / Observe**
   - Inspect world objects for lore and foreshadowing.
2. **Challenge**
   - Encounter hostile patrols or tests.
3. **Fight**
   - Sword strikes, dash, rage burst.
4. **Consequence**
   - Heat buildup, dialogue changes, reputation/alert shifts.
5. **Narrative Beat**
   - Cutscene branch converges back to mainline.

---

## Playable Feature Checklist

## 1) Player Controller (2D action, non-platform)
- 8-direction movement
- Light attack combo (3 hits)
- Charged radial slash
- Dash with short invulnerability
- Rage activation (temporary speed + damage)

## 2) Survival Constraints
- **Heat Meter** increases with dash and rage
- **Overheat** state reduces movement and disables rage
- Recover heat by inactivity / safe zones

## 3) Identity System (slice version)
- NPC card above head:
  - Name
  - Accuracy score
  - State tag (`Verified`, `Flagged`, `Undefined`)
- Rin always appears as `Undefined` to scanners
- Gate NPC dialogue branches on scan result

## 4) Dialogue System
- Node-based with:
  - speaker
  - line
  - philosophy tag (`identity`, `truth`, `undefined`, `control`)
  - optional choice responses

## 5) Encounter System
- Arena lock during combat
- Win condition: eliminate all units
- Loss condition: HP zero -> capture cutscene still proceeds (fail-forward)

---

## Milestones

### M1 — Foundation (Day 1–2)
- Input, movement, camera bounds
- Basic enemy AI (pursue + melee)
- UI frame (HP, heat, rage)

### M2 — Combat & Risk (Day 3–4)
- Combo + dash + radial slash
- Heat generation and overheat penalties
- Arena encounter trigger and resolution

### M3 — Narrative Integration (Day 5)
- Intro cutscenes wired
- Dialogue trees for school, apartment, gate
- Scan/identity check branch

### M4 — Polish (Day 6)
- Screen shake, hit pause, SFX placeholders
- Lighting and color grading for cyberpunk mood
- End-of-slice teaser cutscene

---

## Definition of Done
The slice is complete when:
- A new player can finish start-to-capture flow in < 40 minutes.
- At least one philosophical dialogue choice changes immediate NPC behavior.
- Heat meter meaningfully affects combat decision-making.
- The world clearly communicates Rin as a system-level anomaly.

---

## Immediate Next Task Queue
1. Implement combat state machine and move data table.
2. Implement dialogue JSON loader and branching UI.
3. Block out 3 slice maps (school edge, apartment block, city gate).
4. Script capture cutscene and ∅ teaser stinger.
