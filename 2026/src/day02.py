"""
Advent of Code 2026 - Day 2
https://adventofcode.com/2026/day/2
"""

import sys

CYCLE = "roygbv"
DISTANCE = {c: {} for c in CYCLE}


def fill_distance():
    """
    Precomputes the clockwise distance between every pair of colors.
    """

    for i, c in enumerate(CYCLE):
        for j, k in enumerate(CYCLE):
            if i == j:
                DISTANCE[c][k] = 6

            elif i < j:
                DISTANCE[c][k] = j - i

            else:
                DISTANCE[c][k] = j - i + 6


def parser(fp: str) -> str:
    """
    Parses the input
    """

    with open(fp, 'r', encoding="utf-8") as f:
        line = f.readline().strip()

    return line


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    data: str = 'r' + parser(fp)

    steps = 0
    for i in range(len(data) - 1):
        steps += DISTANCE[data[i]][data[i + 1]]

    return steps


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    data: str = parser(fp)

    occurence = {}
    for c in data:
        if c in occurence:
            occurence[c] += 1
        else:
            occurence[c] = 1

    steps = 0
    last_char: str = 'r'
    while True:
        candidates = [c for c, count in occurence.items() if count > 0]

        if len(candidates) == 0:
            break

        next_char = max(candidates, key=lambda c: DISTANCE[last_char][c])

        steps += DISTANCE[last_char][next_char] + \
            (occurence[next_char] - 1) * 6

        occurence[next_char] = 0
        last_char = next_char

    return steps


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    fill_distance()

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
