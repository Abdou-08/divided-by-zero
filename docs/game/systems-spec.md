# DIVIDED BY ZERO — Systems Specification (V0.1)

## Combat Model

### Player Stats
- HP: 100
- Base Speed: 4.2
- Rage Multiplier: x1.35 speed, x1.25 damage
- Heat Max: 100

### Moveset (Slice)
| Move | Input | Damage | Heat Gain | Notes |
|---|---|---:|---:|---|
| Light 1 | Attack | 14 | 2 | Fast opener |
| Light 2 | Attack chain | 16 | 3 | Forward drift |
| Light 3 | Attack chain | 24 | 5 | Knockback finisher |
| Dash | Dash key + dir | 0 | 8 | 0.18s i-frame |
| Radial Slash | Hold+release | 40 | 20 | 360° ring hit |
| Rage Burst | Rage key | +25% dmg buff | +12/s | Max 5s baseline |

### Heat Rules
- Passive cool rate: -6/s out of combat, -3/s in combat
- Overheat threshold: 100
- Overheat penalties (6s):
  - movement -35%
  - dash disabled
  - rage locked

### Damage Formula
`finalDamage = baseDamage * rageModifier * (1 - targetArmor)`

---

## Enemy Archetypes (Slice)

### Security Baton Unit
- HP: 60
- Speed: 3.8
- Attack: 10
- Pattern: close distance, swing, short retreat

### Scanner Drone
- HP: 35
- Speed: hovering patrol
- Attack: 6 projectile
- Utility: marks Rin as `Undefined`, increasing alert level

### Alert Escalation
- Level 0: passive patrol
- Level 1: investigate zone
- Level 2: active pursuit + reinforcements

---

## Identity System

### Entity Flags
- `verified`
- `flagged`
- `undefined`

### Dialogue Modifiers
- `verified`: neutral lines
- `flagged`: suspicious lines, restricted service
- `undefined`: hostile rejection, forced scans, guard summons

### Rin State
Rin starts and remains `undefined` across the full vertical slice.

---

## Narrative State Keys

Use simple global keys for branching:
- `k_left_school`
- `k_used_calculator_once`
- `k_saw_distorted_face`
- `k_crossed_wall`
- `k_scanned_undefined`
- `k_gate_fight_complete`
- `k_captured`

---

## UI Requirements

### HUD
- HP bar (top-left)
- Heat bar with overheat pulse warning
- Rage icon with active timer
- Target lock marker on nearest threat

### Dialogue UI
- Speaker nameplate
- Line text
- Up to 3 choice buttons
- Philosophy tag marker (small symbol)

---

## Save/Checkpoint Rules (Slice)

Checkpoints:
1. School exit
2. Apartment calculator event
3. Desert arrival
4. City gate pre-scan
5. Arena start
6. Post-capture cutscene

On death:
- Resume from latest checkpoint.
- Preserve major narrative key flags only.
