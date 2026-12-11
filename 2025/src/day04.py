"""
Advent of Code 2025 - Day 4
https://adventofcode.com/2025/day/4
"""

import sys


def parser(fp: str) -> list[str]:
    """
    Parses the input
    """

    with open(fp, 'r', encoding="utf-8") as f:
        lines = [list(line.strip()) for line in f.readlines()]

    return lines


def remove_rolls(grid: list[list[str]]) -> int:
    """
    Takes a grid, modifies it and returns how many rolls have been removed
    """

    count = 0
    neighbors = {}

    for i in range(len(grid[0])):
        for j in range(len(grid)):
            if grid[i][j] == '.':
                continue

            neighbors[(i, j)] = []
            for x in range(-1, 2):
                for y in range(-1, 2):
                    if (x == 0 and y == 0):
                        continue

                    if (i + x < 0) or (i + x >= len(grid[0])):
                        continue

                    if (j + y < 0) or (j + y >= len(grid)):
                        continue

                    neighbors[(i, j)].append(grid[i + x][j + y])

    for (i, j) in neighbors:
        if neighbors[(i, j)].count('@') < 4:
            count += 1
            grid[i][j] = '.'

    return count


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    data = parser(fp)

    return remove_rolls(data)


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    data = parser(fp)

    count = 0
    removed = 0
    while count == 0 or removed != 0:
        removed = remove_rolls(data)
        count += removed

    return count


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
