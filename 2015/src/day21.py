"""
Advent of Code 2015 - Day 21
https://adventofcode.com/2015/day/21
"""

import re
import sys
from itertools import combinations


def parser(fp: str) -> tuple:
    """
    Parses the input.
    """

    with open("2015/data/day21/shop.txt", 'r', encoding="utf-8") as f:
        shop = [line.strip() for line in f.readlines()]

    parsed_shop = ([], [], [])
    shop_category = 0

    for row in shop:
        if row == '':
            shop_category += 1
            continue

        match = re.match(r"\w+(?: \+\d)?\s+(\d+)\s+(\d+)\s+(\d+)", row)

        if match is not None:
            parsed_shop[shop_category].append(
                tuple(map(int, match.groups()))
            )

    with open(fp, 'r', encoding="utf-8") as f:
        lines = [
            int(re.search(r"\d+", line).group())
            for line in f.readlines()
        ]

    return parsed_shop, lines


def solve(fp: str, win: bool = True) -> int:
    """
    Solves either Part 1 or Part 2.
    """

    (weapons, armors, rings), (boss_hp, boss_damage, boss_armor) = parser(fp)

    best_cost = float('inf') if win else 0

    def simulate_round(weapon, armor, rings):
        def get_value(index):
            value = weapon[index]

            if armor is not None:
                value += armor[index]

            value += sum(
                ring[index] for ring in rings
            )

            return value

        damage = get_value(1)
        armor_points = get_value(2)

        character_hp = 100
        boss_hp_copy = boss_hp

        while True:
            boss_hp_copy -= max(1, damage - boss_armor)

            if boss_hp_copy <= 0:
                return True

            character_hp -= max(1, boss_damage - armor_points)

            if character_hp <= 0:
                return False

    for weapon in weapons:
        for armor in [None] + armors:
            for num_rings in range(3):
                for selected_rings in combinations(rings, num_rings):

                    cost = (
                        weapon[0]
                        + (armor[0] if armor is not None else 0)
                        + sum(ring[0] for ring in selected_rings)
                    )

                    if win and cost >= best_cost:
                        continue

                    if not win and cost <= best_cost:
                        continue

                    if simulate_round(weapon, armor, selected_rings) == win:
                        best_cost = cost

    return best_cost


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    return solve(fp, win=True)


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    return solve(fp, win=False)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
