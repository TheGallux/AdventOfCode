"""
Advent of Code 2026 - Day 4
https://adventofcode.com/2026/day/4
"""

import sys


def parser(fp: str) -> list[int]:
    """
    Parses the input
    """

    with open(fp, 'r', encoding="utf-8") as f:
        lines = f.readlines()

    lines = [line.strip() for line in lines]

    return lines


def find_cycle(barcode):
    """
    Find the shortest sequence to be repeated to fill a barcode.
    """

    n = len(barcode)

    for k in range(1, n + 1):
        pattern = [None] * k
        valid = True

        for i, color in enumerate(barcode):
            if color == '?':
                continue

            j = i % k

            if pattern[j] is None:
                pattern[j] = color

            elif pattern[j] != color:
                valid = False
                break

        if valid:
            return k

    return n


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    lines = parser(fp)

    return sum(find_cycle(line) for line in lines)


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    lines = parser(fp)

    return find_cycle(''.join(lines))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
