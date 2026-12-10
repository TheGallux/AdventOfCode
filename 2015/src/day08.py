"""
Advent of Code 2015 - Day 9
https://adventofcode.com/2015/day/9
"""

import re
import sys


def parser(fp: str) -> list[str]:
    """
    Parses the input
    """

    with open(fp, 'r', encoding="utf-8") as f:
        lines = [line.strip() for line in f.readlines()]

    return lines


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    lines = parser(fp)

    total = 0

    for line in lines:
        total += 2
        total += len(re.findall(r'\\\\|\\"|\\x[0-9a-fA-F]{2}', line))

        total += 2 * len(re.findall(r'\\x[0-9a-fA-F]{2}', line))

    return total


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    lines = parser(fp)

    total = 0

    for line in lines:
        encoded_length = len(line) + 2
        encoded_length += line.count('"')
        encoded_length += line.count('\\')

        total += encoded_length - len(line)

    return total


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
