"""
Advent of Code 2015 - Day 10
https://adventofcode.com/2015/day/10
"""

import sys


def parser(fp: str) -> str:
    """
    Parses the input
    """

    with open(fp, 'r', encoding="utf-8") as f:
        line = f.readline().strip()

    return line


def look_and_say(string: str) -> str:
    """
    Implements look and say sequence
    https://en.wikipedia.org/wiki/Look-and-say_sequence
    """

    strings = []

    accumulator = string[0]
    for c in string[1:]:
        if c == accumulator[0]:
            accumulator += c
        else:
            strings.append(accumulator)
            accumulator = c
    strings.append(accumulator)

    return ''.join([str(len(e)) + e[0] for e in strings])


def solver(fp: str, iterations: int) -> int:
    """
    Solves the problem by taking a number of iterations as input
    """

    line = parser(fp)

    for _ in range(iterations):
        line = look_and_say(line)

    return len(line)


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    return solver(fp, 40)


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    return solver(fp, 50)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
