"""
Advent of Code 2015 - Day 20
https://adventofcode.com/2015/day/20
"""

import sys


def parser(fp: str) -> int:
    """
    Parses the input
    """

    with open(fp, 'r', encoding="utf-8") as f:
        line = int(f.readline())

    return line


def solve(target: int, presents: int, limit: int = 0) -> int:
    """
    Finds the first house receiving at least `target` presents.
    """

    houses = [0] * (target // presents + 1)

    for elf in range(1, len(houses)):
        visits = 0

        for house in range(elf, len(houses), elf):
            if limit and visits >= limit:
                break

            houses[house] += elf * presents
            visits += 1

    for house, total in enumerate(houses):
        if total >= target:
            return house

    raise ValueError("No solution found")


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    return solve(parser(fp), 10)


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    return solve(parser(fp), 11, 50)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
