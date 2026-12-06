"""
Advent of Code 2015 - Day 17
https://adventofcode.com/2015/day/17
"""

import sys


def parser(fp: str) -> list[str]:
    """
    Parses the input
    """

    with open(fp, 'r', encoding="utf-8") as f:
        lines = f.readlines()

    lines = sorted([int(line.strip()) for line in lines], reverse=True)

    return lines


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    lines = parser(fp)

    def helper(i: int, target: int) -> int:
        """
        Returns the number of combinations allowing to hold `target`
        """
        if target < 0:
            return 0

        if i == len(lines):
            return 1 if target == 0 else 0

        return helper(i + 1, target) + helper(i + 1, target - lines[i])

    return helper(0, 150)


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    def helper(lst: list[int]) -> list[tuple(int, int)]:
        """
        Returns the different combinations allowing to hold `target`
        """
        if len(lst) == 0:
            return [(0, 0)]

        rec_list = helper(lst[1:])
        return rec_list + [(lst[0] + x, n + 1) for x, n in rec_list]

    lines = parser(fp)

    valid = [(x, n) for x, n in helper(lines) if x == 150]
    mini = min(n for x, n in valid)
    return sum(1 for x, n in valid if n == mini)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
