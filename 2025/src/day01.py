"""
Advent of Code 2025 - Day 1
https://adventofcode.com/2025/day/1
"""

import sys


def parser(fp: str) -> list[tuple[str, int]]:
    """
    Parses the input
    """

    with open(fp, 'r', encoding="utf-8") as f:
        lines = [(line[0], int(line[1:])) for line in f.readlines()]

    return lines


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    data = parser(fp)

    counter = 0
    dial = 50

    for rotation in data:
        direction = -1 if rotation[0] == 'L' else 1

        dial = (direction * rotation[1] + dial + 100) % 100
        if dial == 0:
            counter += 1

    return counter


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    data = parser(fp)

    counter = 0
    dial = 50

    for rotation in data:
        start = dial
        direction = -1 if rotation[0] == 'L' else 1
        end = (dial + direction * rotation[1]) % 100

        if direction == 1:
            base = (100 - start) % 100
        else:
            base = start

        if base == 0:
            base = 100

        if base <= rotation[1]:
            counter += 1 + (rotation[1] - base) // 100

        dial = end

    return counter


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
