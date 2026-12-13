"""
Advent of Code 2026 - Day 11
https://adventofcode.com/2026/day/11
"""

import re
import sys


def parser(fp: str) -> list[str]:
    """
    Parses the input
    """

    def parse_int(string: str | None) -> int | str | None:
        try:
            return int(string)
        except (TypeError, ValueError):
            return string

    with open(fp, 'r', encoding="utf-8") as f:
        lines = f.readlines()

    patterns = [
        re.compile(r"acc = acc (\+) (-?\d+)(?: if acc (.) (-?\d+))?"),
        re.compile(r"acc = (-?\d+) (-) acc(?: if acc (.) (-?\d+))?"),
    ]

    data = []
    for line in lines:
        for i, pattern in enumerate(patterns):
            match = pattern.match(line)

            if bool(match):
                values = tuple(parse_int(e) for e in match.groups())

                if i == 0:
                    data.append(('+', values[1], values[2], values[3]))
                else:
                    data.append(('-', values[0], values[2], values[3]))
                break

    return data


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    lines = parser(fp)

    acc = 2026
    for op, n, relation, threshold in lines:
        if relation is not None and threshold is not None:
            if relation == '<' and not acc < threshold:
                continue

            if relation == '>' and not acc > threshold:
                continue

            if relation not in ('<', '>'):
                raise RuntimeError("Found a non valid comparaison operator!"
                                   f" '{relation}'.")

        if op == '+':
            acc += n

        else:
            acc = n - acc

    return acc


def merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """
    Merge overlapping or adjacent intervals.
    """

    intervals.sort()

    merged = [intervals[0]]

    for low, high in intervals[1:]:
        prev_low, prev_high = merged[-1]

        if low <= prev_high + 1:
            merged[-1] = (prev_low, max(prev_high, high))
        else:
            merged.append((low, high))

    return merged


def part2(fp: str) -> int:
    """
    Solves Part 2 using interval arithmetic.
    """

    lines = parser(fp)

    possible = [(2026, 2026)]

    for op, a, condition, threshold in reversed(lines):
        previous = []

        for low, high in possible:

            if op == '+':
                candidate = (low - a, high - a)
            else:
                candidate = (a - high, a - low)

            if condition is None:
                previous.append(candidate)

            elif condition == '<':
                new_low = candidate[0]
                new_high = min(candidate[1], threshold - 1)

                if new_low <= new_high:
                    previous.append((new_low, new_high))

                new_low = max(low, threshold)

                if new_low <= high:
                    previous.append((new_low, high))

            elif condition == '>':
                new_low = max(candidate[0], threshold + 1)
                new_high = candidate[1]

                if new_low <= new_high:
                    previous.append((new_low, new_high))

                new_high = min(high, threshold)

                if low <= new_high:
                    previous.append((low, new_high))

        possible = merge_intervals(previous)

    return sum(high - low + 1 for low, high in possible)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
