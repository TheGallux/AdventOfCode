"""
Advent of Code 2015 - Day 12
https://adventofcode.com/2015/day/12
"""

import sys
import json


def solver(fp: str, ignore_red: bool) -> int:
    """
    Solves both parts by opening the json and launching an helper
    """

    def int_finder(obj, ignore_red: bool) -> int:
        """
        Goes recursivly the object to sum the ints, and ignore them if 'red' is
        found according to the flag
        """
        if isinstance(obj, (list, tuple)):
            return sum(int_finder(e, ignore_red) for e in obj)

        if isinstance(obj, dict):
            if ignore_red and ("red" in obj.keys() or "red" in obj.values()):
                return 0
            return sum(int_finder(e, ignore_red) for e in obj.items())

        if isinstance(obj, int):
            return obj

        return 0

    with open(fp, 'r', encoding="utf-8") as f:
        obj = json.load(f)

    return int_finder(obj, ignore_red)


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    return solver(fp, False)


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    return solver(fp, True)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
