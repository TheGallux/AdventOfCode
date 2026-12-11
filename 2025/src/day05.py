"""
Advent of Code 2025 - Day 5
https://adventofcode.com/2025/day/5
"""

import sys


def parser(fp: str) -> tuple[list[tuple[int, int]], list[int]]:
    """
    Parses the input
    """

    with open(fp, 'r', encoding="utf-8") as f:
        lines = [line.strip() for line in f.readlines()]

    ranges = []
    ids = []
    switch = True
    for line in lines:
        if line == '':
            switch = False
            continue

        if switch:
            low, high = line.split('-')
            ranges.append((int(low), int(high)))

        else:
            ids.append(int(line))

    return ranges, ids


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    ranges, values = parser(fp)

    counter = 0
    for val in values:
        for low, high in ranges:
            if low <= val <= high:
                counter += 1
                break

    return counter


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    ranges, _ = parser(fp)

    ranges.sort(key=lambda x: x[0])
    merged = []
    for low, high in ranges:
        if not merged:
            merged.append((low, high))
        else:
            last_low, last_high = merged[-1]
            if low <= last_high + 1:
                merged[-1] = (last_low, max(last_high, high))
            else:
                merged.append((low, high))

    return sum(high - low + 1 for low, high in merged)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
