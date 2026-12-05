"""
Advent of Code 2015 - Day 7
https://adventofcode.com/2015/day/7
"""

import sys
import re

from collections import deque


def parser(fp: str) -> deque[tuple[str, str]]:
    """
    Parses the input
    """

    with open(fp, 'r', encoding="utf-8") as f:
        lines = f.readlines()

    lines = deque([line.strip().split("->") for line in lines])

    return lines


def solver(lines: deque[tuple[str, str]], values: dict):
    """
    Solves day 1 & day 2 using memory given as entry
    """

    def get_value(string: str) -> int:
        string = string.strip()
        if string.isnumeric():
            return int(string)
        return values[string]

    patterns = {
        re.compile(r"^(.+) AND (.+)"):
        lambda x, y: get_value(x) & get_value(y),

        re.compile(r"^(.+) OR (.+)"):
        lambda x, y: get_value(x) | get_value(y),

        re.compile(r"^NOT (.+)"):
        lambda x: ~get_value(x) & 0xFFFF,

        re.compile(r"^(.+) RSHIFT (.+)"):
        lambda x, y: get_value(x) >> get_value(y),

        re.compile(r"^(.+) LSHIFT (.+)"):
        lambda x, y: get_value(x) << get_value(y),

        re.compile(r"^(.+)"):
        get_value,
    }

    while lines:
        remaining = len(lines)

        for _ in range(remaining):
            source, destination = lines.popleft()
            destination = destination.strip()

            if destination in values:
                continue

            try:
                for pattern, operation in patterns.items():
                    match = pattern.fullmatch(source.strip())

                    if match:
                        values[destination] = \
                            operation(*match.groups()) & 0xFFFF
                        break

            except KeyError:
                lines.append((source, destination))

        if len(lines) == remaining:
            raise RuntimeError("Unable to resolve remaining wires")

    return values['a']


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    lines = parser(fp)

    return solver(lines, {})


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    lines = parser(fp)
    a_value = solver(lines.copy(), {})

    return solver(deque(
        (source, destination)
        for source, destination in lines
        if destination.strip() != 'b'
    ), {'b': a_value})


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
