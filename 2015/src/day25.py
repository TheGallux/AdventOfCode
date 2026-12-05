"""
Advent of Code 2015 - Day 25
https://adventofcode.com/2015/day/25
"""

import sys


def parser(fp: str) -> list[str]:
    """
    Parses the input
    """

    with open(fp, 'r', encoding="utf-8") as f:
        line = f.readline().strip()[80:-1]

    return [int(e) for e in line.split(", column ")]


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    row, column = parser(fp)

    target = ((row + column - 2) * (row + column - 1)) // 2 + column
    code = 20151125

    for _ in range(target - 1):
        code = (code * 252533) % 33554393

    return code


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")
