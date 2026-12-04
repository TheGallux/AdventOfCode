"""
Advent of Code 2015 - Day 2
https://adventofcode.com/2015/day/2
"""

import sys


def parser(fp: str) -> list[tuple[int, int, int]]:
    """
    Parses the input
    """

    with open(fp, 'r', encoding="utf-8") as f:
        lines = f.readlines()

    lines = list(map(
        lambda x: (int(x[0]), int(x[1]), int(x[2])),
        [line.strip().split('x') for line in lines]
    ))

    return lines


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    def products(sides: tuple[int, int, int]) -> tuple[int, int, int]:
        """

        """

        return (
            sides[0] * sides[1],
            sides[0] * sides[2],
            sides[1] * sides[2],
        )

    lines = parser(fp)

    paper = 0
    for line in lines:
        sides_product = products(line)

        paper += 2 * sum(sides_product) + min(sides_product)

    return paper


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    lines = parser(fp)

    ribbon = 0
    for (length, width, height) in lines:

        lenghts = [length, width, height]
        lenghts.remove(max(lenghts))

        ribbon += 2 * (lenghts[0] + lenghts[1]) + length * width * height

    return ribbon


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
