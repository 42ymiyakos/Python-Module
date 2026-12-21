import random


ACHIEVEMENT = [
    'Crafting Genius',
    'Strategist',
    'World Savior',
    'Speed Runner',
    'Survivor',
    'Master Explorer',
    'Treasure Hunter',
    'Unstoppable',
    'First Steps',
    'Collector Supreme',
    'Untouchable',
    'Sharp Mind',
    'Boss Slayer',
    'Hidden Path Finder',
    'Dragon Tamer',
    'Night Owl',
    'Perfectionist',
    'Lucky Strike',
    'Combo King',
    'Pacifist',
    'Marathon Runner',
    'Gold Hoarder',
    'Monster Hunter',
    'Puzzle Solver',
    'Shadow Walker',
    'Legend Reborn',
    'Iron Will',
    'Sky Diver',
    'Deep Diver',
    'Beast Master',
    'Potion Brewer',
    'Lore Keeper',
    'Map Maker',
    'Silent Blade',
    'Fire Starter',
    'Frost Bite',
    'Storm Caller',
    'Team Player',
    'Lone Wolf',
    'Completionist'
]


def gen_player_achievements() -> set[str]:
    half = len(ACHIEVEMENT) // 2
    count = random.randint(half - 3, half + 3)
    picked = random.sample(ACHIEVEMENT, count)
    return set(picked)


def main() -> None:
    alice = gen_player_achievements()
    bob = gen_player_achievements()
    charlie = gen_player_achievements()
    dylan = gen_player_achievements()

    print("=== Achievement Tracker System ===")

    print()
    print(f"Player Alice: {alice}")
    print(f"Player Bob: {bob}")
    print(f"Player Charlie: {charlie}")
    print(f"Player Dylan: {dylan}")

    print()
    print(f"All distinct achievements: {alice.union(bob, charlie, dylan)}")

    print()
    print(f"Common achievements: {alice.intersection(bob, charlie, dylan)}")

    print()
    print(f"Only Alice has: {alice.difference(bob, charlie, dylan)}")
    print(f"Only Bob has: {bob.difference(alice, charlie, dylan)}")
    print(f"Only Charlie has: {charlie.difference(alice, bob, dylan)}")
    print(f"Only Dylan has: {dylan.difference(alice, bob, charlie)}")

    all_achievements = set(ACHIEVEMENT)
    print()
    print(f"Alice is missing: {all_achievements.difference(alice)}")
    print(f"Bob is missing: {all_achievements.difference(bob)}")
    print(f"Charlie is missing: {all_achievements.difference(charlie)}")
    print(f"Dylan is missing: {all_achievements.difference(dylan)}")


if __name__ == "__main__":
    main()
