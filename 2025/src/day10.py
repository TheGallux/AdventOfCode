"""
Advent of Code 2025 - Day 10
https://adventofcode.com/2025/day/10
"""

import re
import sys

from collections import deque
from functools import reduce


def parser(fp: str) -> list[str]:
    """
    Parses the input
    """

    def to_binary(numbers: str, string) -> int:
        return reduce(
            lambda acc, value: acc | value,
            [
                1 << (len(string) - int(n) - 1)
                for n in numbers
            ],
            0
        )

    with open(fp, 'r', encoding="utf-8") as f:
        lines = [line.strip() for line in f.readlines()]

    data = []
    for line in lines:
        match = re.match(
            r"\[([.#]+)\] ((?:\((?:\d+,)*\d+\) )+){((?:\d+,)*\d+)}", line
        )

        parsed = []
        for i, string in enumerate(match.groups()):
            if i == 0:
                parsed.append(reduce(
                    lambda acc, value: acc | value,
                    [
                        1 << (len(string) - j - 1)
                        for j, c in enumerate(string) if c == '#'
                    ],
                    0
                ))

            if i == 1:
                parsed.append([
                    to_binary(button.split(','), match.group(1))
                    for button in re.findall(r"\(([\d,]+)\)", string)
                ])

            if i == 2:
                parsed.append(list(
                    map(int, string.split(','))
                ))

        data.append(parsed)

    return data


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    def solver(final_config: int, buttons: list[int]) -> int:
        seen = set()
        queue = deque()
        queue.append((0, 0))

        while queue:
            value, depth = queue.popleft()

            if value in seen:
                continue
            seen.add(value)

            if value ^ final_config == 0:
                return depth

            for button in buttons:
                queue.append((value ^ button, depth + 1))

        raise ValueError("No Solution has been found for part 1!")

    lines = parser(fp)

    return sum(solver(final_config, buttons)
               for final_config, buttons, _ in lines)


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    lines = parser(fp)

    return None


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
