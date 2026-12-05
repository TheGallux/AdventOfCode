"""
Advent of Code 2015 - Day 6
https://adventofcode.com/2015/day/6
"""

import sys


def parser(fp: str) -> list[str]:
    """
    Parses the input
    """

    def parse_line(line: str) -> \
            list[tuple[str, tuple[int, int], tuple[int, int]]]:

        def parse_point(point: str) -> tuple[int, int]:
            return tuple(int(n) for n in point.split(','))

        line = line.split(' ')
        if line[1] == "on" or line[1] == "off":
            parsed = [line[1]]

            parsed.append((parse_point(line[2])))
            parsed.append((parse_point(line[4])))

        elif line[0] == "toggle":
            parsed = [line[0]]

            parsed.append((parse_point(line[1])))
            parsed.append((parse_point(line[3])))

        else:
            raise ValueError(f"{line} is not a valid line to parse")

        return parsed

    with open(fp, 'r', encoding="utf-8") as f:
        lines = f.readlines()

    lines = [parse_line(line.strip().lower()) for line in lines]

    return lines


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    lines = parser(fp)

    grid: list[list[bool]] = [[False] * 1000 for _ in range(1000)]
    vtable = {
        "on": lambda x: True,
        "off": lambda x: False,
        "toggle": lambda x: not x,
    }

    for line in lines:
        min_x, min_y = line[1]
        max_x, max_y = line[2]

        for x in range(min_x, max_x + 1):
            for y in range(min_y, max_y + 1):
                grid[x][y] = vtable[line[0]](grid[x][y])

    return len(list(filter(lambda x: x, [
        x
        for xs in grid
        for x in xs
    ])))


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    lines = parser(fp)

    grid: list[list[int]] = [[0] * 1000 for _ in range(1000)]
    vtable = {
        "on": lambda x: x + 1,
        "off": lambda x: max(0, x - 1),
        "toggle": lambda x: x + 2,
    }

    for line in lines:
        min_x, min_y = line[1]
        max_x, max_y = line[2]

        for x in range(min_x, max_x + 1):
            for y in range(min_y, max_y + 1):
                grid[x][y] = vtable[line[0]](grid[x][y])

    return sum(sum(row) for row in grid)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
