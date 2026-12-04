"""
Advent of Code 2015 - Day 3
https://adventofcode.com/2015/day/3
"""

import sys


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

    line = parser(fp)

    visited = set({(0, 0)})
    x, y = 0, 0
    for c in line:
        if c == '^':
            y += 1
        elif c == '>':
            x += 1
        elif c == 'v':
            y -= 1
        elif c == '<':
            x -= 1
        else:
            raise ValueError(f"'{c}' is not a valid movement character!")

        visited.add((x, y))

    return len(visited)


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    line = parser(fp)

    visited = set({(0, 0)})
    santas = [[0, 0], [0, 0]]
    for i, c in enumerate(line):
        if c == '^':
            santas[i % 2][1] += 1
        elif c == '>':
            santas[i % 2][0] += 1
        elif c == 'v':
            santas[i % 2][1] -= 1
        elif c == '<':
            santas[i % 2][0] -= 1
        else:
            raise ValueError(f"'{c}' is not a valid movement character!")

        visited.add((santas[i % 2][0], santas[i % 2][1]))

    return len(visited)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
