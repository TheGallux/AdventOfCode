"""
Advent of Code 2015 - Day 1
https://adventofcode.com/2015/day/1
"""

import sys


def parser(fp: str) -> list[str]:
    """
    Parses the input
    """

    lines = []

    with open(fp, 'r', encoding="utf-8") as file:
        for line in file:
            lines.append(line.strip())

    return lines[0]


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    data = parser(fp)

    floor = 0
    for c in data:
        if c == '(':
            floor += 1

        elif c == ')':
            floor -= 1

        else:
            raise ValueError("Input contains another character than '(' and"
                             f"')' ({c})")

    return floor


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    data = parser(fp)

    position = 1
    floor = 0
    for c in data:
        if c == '(':
            floor += 1

        elif c == ')':
            floor -= 1

        else:
            raise ValueError("Input contains another character than '(' and"
                             f"')' ({c})!")

        if floor == -1:
            break

        position += 1

    else:
        raise ValueError("This input never reached floor -1!")

    return position


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
