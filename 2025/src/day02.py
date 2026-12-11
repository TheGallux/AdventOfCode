"""
Advent of Code 2025 - Day 2
https://adventofcode.com/2025/day/2
"""

import re
import sys


def parser(fp: str) -> list[str]:
    """
    Parses the input
    """

    with open(fp, 'r', encoding="utf-8") as f:
        lines = [
            tuple(map(int, rang.split('-')))
            for line in f
            for rang in line.strip().split(',')
        ]

    return lines


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    def is_invalid_id(nb: int) -> bool:
        return bool(re.match(r"^(.+)\1$", str(nb)))

    data = parser(fp)

    counter = 0

    for start, end in data:
        while start != end + 1:

            if is_invalid_id(start):
                counter += start

            start += 1

    return counter


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    def is_invalid_id(nb: int) -> bool:
        return bool(re.match(r"^(.+)\1+$", str(nb)))

    data = parser(fp)
    counter = 0

    for start, end in data:
        while start != end + 1:

            if is_invalid_id(start):
                counter += start

            start += 1

    return counter


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
