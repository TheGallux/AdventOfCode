"""
Advent of Code 2026 - Day 1
https://adventofcode.com/2026/day/1
"""

from sys import argv

from functools import reduce


def parser(fp: str) -> list[int]:
    """
    Parses the input
    """

    with open(fp, 'r', encoding="utf-8") as f:
        lines = f.readlines()

    lines = [int(line.strip()) for line in lines]

    return lines


def solver(fp: str, reversed: bool) -> list[int]:
    """
    Common solver for part 1 & 2
    Returns the solted list of IDs
    """

    lines = parser(fp)

    occurrence = {}
    for number in lines:
        if number in occurrence:
            occurrence[number] += 1

        else:
            occurrence[number] = 1

    sorted_occurrence = sorted(
        list(occurrence.items()),
        key=lambda x: x[1],
        reverse=reversed
    )

    numbers = reduce(
        lambda result, current: result * current,
        [e[0] for e in sorted_occurrence[:3]],
        1
    )

    return numbers


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    return solver(fp, True)


def part2(fp):
    """
    Solves Part 2
    """

    return solver(fp, False)


if __name__ == "__main__":
    if len(argv) != 2:
        exit(1)

    filepath = argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
