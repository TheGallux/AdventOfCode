"""
Advent of Code 2026 - Day 8
https://adventofcode.com/2026/day/8
"""

import re
import sys

from math import ceil, sqrt


def parser(fp: str) -> list[str, int, int]:
    """
    Parses the input
    """

    with open(fp, 'r', encoding="utf-8") as f:
        lines = f.readlines()

    patterns = [
        re.compile(r"Seed: (.+)"),
        re.compile(r"Password start: ([0-9]+)"),
        re.compile(r"Password length: ([0-9]+)"),
    ]

    data = []
    for line in lines:
        for pattern in patterns:
            match = pattern.match(line)

            if bool(match):
                for token in match.groups():
                    data.append(int(token) if token.isnumeric() else token)

    return (data[0], data[1], data[2])


def solver(fp: str, offset: int) -> str:
    """
    Solves both part 1 and 2
    """

    string, start, length = parser(fp)
    start += offset

    def get_nth_string_length(n):
        """
        Returns the lenght of the string at the nth step, without having the
        string
        """
        return len(string) + (n * (n + 1)) // 2

    def lookup(indices, n):
        while n > 0:
            length_prev_string = get_nth_string_length(n - 1)

            for j, i in enumerate(indices):
                if i >= length_prev_string:
                    indices[j] = 2 * n - 2 - (i - length_prev_string)

            n -= 1

        return ''.join(string[i] for i in indices)

    steps = ceil(
        (sqrt(1 + 8 * (start + length - len(string))) - 1) / 2
    )

    return lookup(list(range(start - 1, start + length - 1)), steps)


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    return solver(fp, 0)


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    return solver(fp, 100_000_000_000_000)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
