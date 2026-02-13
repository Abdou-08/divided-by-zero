#!/usr/bin/env python3
"""DIVIDED BY ZERO - CLI Vertical Slice Prototype

A small playable terminal prototype based on the Episode 01 design docs.
"""

from __future__ import annotations

import random
from dataclasses import dataclass


@dataclass
class Player:
    hp: int = 100
    heat: int = 0
    rage_turns: int = 0

    @property
    def rage_active(self) -> bool:
        return self.rage_turns > 0


def ask_choice(prompt: str, options: list[str]) -> int:
    print(f"\n{prompt}")
    for idx, option in enumerate(options, start=1):
        print(f"  {idx}) {option}")

    while True:
        raw = input("> ").strip()
        if raw.isdigit() and 1 <= int(raw) <= len(options):
            return int(raw) - 1
        print("Please enter a valid option number.")


def line(speaker: str, text: str) -> None:
    print(f"\n[{speaker}] {text}")


def beat_school_roof() -> None:
    line("Father", "A theorem is not a belief. It stands whether you kneel or not.")
    choice = ask_choice(
        "How does Rin respond?",
        [
            "Then why fear my answer?",
            "Maybe I don't belong here.",
        ],
    )
    if choice == 0:
        line("Rin", "You call it proof. I call it permission to ignore everything else.")
    else:
        line("Rin", "If your truth has no room for me, it was never universal.")
    line("Father", "From this moment, you are not my son.")


def beat_stranger() -> None:
    line("Narrator", "Night streets. Neon rain. A stranger in a still white coat.")
    line("Stranger", "Take good care of it.")
    line("Narrator", "Inside the box: an old calculator and a warning note.")
    input("\nPress Enter to use the calculator (0 ÷ 0)...")
    line("System", "INPUT ACCEPTED: 0 ÷ 0")
    line("Narrator", "A distorted face flashes across the screen. Then darkness.")


def beat_gate_dialogue() -> None:
    line("Gate Scanner", "ENTRY STATUS: UNDEFINED. NO NUMERICAL CITIZEN RECORD FOUND.")
    choice = ask_choice(
        "How do you answer the guards?",
        ["I'm just trying to pass.", "Maybe your system is wrong.", "..."],
    )
    responses = [
        "Undefined entries don't pass. They get processed.",
        "The system is never wrong. Detain him.",
        "Silence confirms non-cooperation. Detain him.",
    ]
    line("Guard", responses[choice])


def clamp_stats(player: Player) -> None:
    player.hp = max(0, min(100, player.hp))
    player.heat = max(0, min(100, player.heat))


def cool_down(player: Player, amount: int = 6) -> None:
    player.heat -= amount
    clamp_stats(player)


def show_stats(player: Player, enemy_hp: int) -> None:
    rage = f"ON ({player.rage_turns} turns)" if player.rage_active else "OFF"
    print(f"\n=== HP:{player.hp} | HEAT:{player.heat}/100 | RAGE:{rage} | ENEMY:{enemy_hp} ===")


def overheat_penalty(player: Player) -> bool:
    if player.heat < 100:
        return False
    line("System", "OVERHEAT — systems throttled. Dash and Rage are disabled for this turn.")
    player.hp -= 8
    player.heat = 70
    clamp_stats(player)
    return True


def combat_gate_arena(player: Player) -> bool:
    line("System", "ALERT LEVEL 2. FORCE AUTHORIZED.")
    line("Narrator", "Three baton units and a scanner drone close in.")

    enemy_hp = 120
    while player.hp > 0 and enemy_hp > 0:
        show_stats(player, enemy_hp)
        overheated = overheat_penalty(player)

        options = ["Light Combo", "Radial Slash", "Recover"]
        if not overheated:
            options.insert(1, "Dash Strike")
            options.append("Activate Rage")

        move = options[ask_choice("Choose an action:", options)]

        damage = 0
        if move == "Light Combo":
            damage = random.randint(12, 22)
            player.heat += 5
        elif move == "Dash Strike":
            damage = random.randint(10, 18)
            player.heat += 8
        elif move == "Radial Slash":
            damage = random.randint(26, 38)
            player.heat += 20
        elif move == "Activate Rage":
            if player.rage_active:
                line("System", "Rage already active.")
            else:
                player.rage_turns = 3
                player.heat += 10
                line("System", "RAGE BURST ACTIVE.")
        elif move == "Recover":
            cool_down(player, amount=14)
            line("Narrator", "Rin resets his stance and controls his breathing.")

        if player.rage_active and damage > 0:
            damage = int(damage * 1.25)

        enemy_hp -= damage
        if damage > 0:
            line("Rin", f"Attack lands for {damage} damage.")

        clamp_stats(player)

        if enemy_hp <= 0:
            break

        enemy_damage = random.randint(8, 16)
        if player.rage_active:
            enemy_damage = max(4, enemy_damage - 2)

        player.hp -= enemy_damage
        player.heat += 2
        clamp_stats(player)
        line("Enemy", f"Counterattack deals {enemy_damage} damage.")

        if player.rage_turns > 0:
            player.rage_turns -= 1

        cool_down(player, amount=3)

    return enemy_hp <= 0


def ending(win: bool) -> None:
    if win:
        line("Narrator", "The arena falls silent. Rin stands, shaking, still Undefined.")
    else:
        line("Narrator", "Rin collapses under coordinated strikes.")

    line("Narrator", "Restraints lock around his limbs. A transport door slams shut.")
    line("Narrator", "On a distant ruin, masked figures watch in silence: ∅")
    print("\nEPISODE 01 COMPLETE — THE EMPTY SET IS WATCHING")


def main() -> None:
    print("=" * 56)
    print("DIVIDED BY ZERO — CLI PROTOTYPE (Episode 01: Undefined Entry)")
    print("=" * 56)
    print("\nControls: type option numbers and press Enter.")

    beat_school_roof()
    beat_stranger()

    line("Narrator", "You wake in a desert under two suns and walk toward a colossal wall.")
    beat_gate_dialogue()

    player = Player()
    win = combat_gate_arena(player)
    ending(win)


if __name__ == "__main__":
    main()
