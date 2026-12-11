"""
Advent of Code 2026 - Day 3
https://adventofcode.com/2026/day/3
"""

import sys


def parser(fg: str) -> list[list[int]]:
    """
    Parses the input
    """

    with open(fg, 'r', encoding="utf-8") as f:
        lines = [list(map(int, line.strip())) for line in f.readlines()]

    return lines


def part1(fg: str) -> int:
    """
    Solves Part 1
    """

    data = parser(fg)

    acc = 0

    for line in data:
        index_max = line.index(max(line[:-1]))
        second_max = line.index(max(line[index_max + 1:]))

        acc += 10 * line[index_max] + line[second_max]

    return acc


def part2(fg: str) -> int:
    """
    Solves Part 2
    """

    data = parser(fg)

    def biggest_substring(array: list[int]) -> int:
        """
        Returns the biggest number possible taking 12 character of the number
        """
        stack = []
        i = len(array) - 12

        for c in array:
            while stack and c > stack[-1] and i > 0:
                stack.pop()
                i -= 1
            stack.append(c)

        stack = stack[:12]

        return sum(10**i * stack[11 - i] for i in range(len(stack)))

    return sum(biggest_substring(line) for line in data)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
