"""
Advent of Code 2015 - Day 19
https://adventofcode.com/2015/day/19
"""

import re
import sys


def parser(fp: str) -> tuple[list[tuple[str, str]], str]:
    """
    Parses the input
    """

    with open(fp, 'r', encoding="utf-8") as f:
        lines = f.readlines()

    string = lines[-1].strip()
    lines = [line.strip().split(" => ") for line in lines[:-2]]

    return lines, string


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    lines, string = parser(fp)

    transformations = set()

    for src, dest in lines:
        for m in re.finditer(f"(?={re.escape(src)})", string):
            new_string = (
                string[:m.start()] + dest + string[m.start() + len(src):]
            )
            transformations.add(new_string)

    return len(transformations)


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    # TODO: Do part 2

    return None


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
