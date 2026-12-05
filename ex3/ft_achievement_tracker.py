#!/usr/bin/env python3

import random

achievements: list[str] = [
    'Crafting Genius', 'Strategist', 'World Savior', 'Speed Runner',
    'Survivor', 'Master Explorer', 'Treasure Hunter', 'Unstoppable',
    'First Steps', 'Collector Supreme', 'Untouchable', 'Sharp Mind',
    'Boss Slayer']


def gen_player_achievement() -> set[str]:
    return set(random.sample(achievements, random.randint(4, 10)))


def main() -> None:
    print("=== Achievement Tracker System ===\n")
    names: list[str] = ["Alice", "Bob", "Charlie", "Dylan"]
    players: dict[str, set[str]] = {}
    for name in names:
        players[name] = gen_player_achievement()
    for name in players:
        print(f"Player {name}: {players[name]}")
    all_distinct: set[str] = set()
    common: set[str] = set(achievements)
    for name in players:
        all_distinct = set.union(all_distinct, players[name])
        common = set.intersection(common, players[name])
    print(f"\nAll distinct achievements: {all_distinct}")
    print(f"\nCommon achievements: {common}")
    for name in players:
        others: set[str] = set()
        for other in players:
            if other != name:
                others = set.union(others, players[other])
        only = set.difference(players[name], others)
        print(f"Only {name} has: {only}")
    print()
    for name in players:
        missing = set.difference(set(achievements), players[name])
        print(f"{name} is missing: {missing}")


if __name__ == "__main__":
    main()
