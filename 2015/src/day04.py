"""
Advent of Code 2015 - Day 4
https://adventofcode.com/2015/day/4
"""

import sys
import hashlib


def parser(fp: str) -> str:
    """
    Parses the input
    """

    with open(fp, 'r', encoding="utf-8") as f:
        line = f.readline().strip()

    return line


def solver(fp: str, number_of_zeroes: int) -> int:
    """
    Computes MD5 until finding the right number of leading zeroes
    """

    line = parser(fp)

    hashed = ""
    i = 0
    while hashed[:number_of_zeroes] != "0" * number_of_zeroes:
        i += 1

        to_hash = line + str(i)
        hashed = hashlib.md5(to_hash.encode()).hexdigest()

    return i


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    return solver(fp, 5)


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    return solver(fp, 6)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
