"""
Advent of Code 2026 - Day 3
https://adventofcode.com/2026/day/3
"""

import sys


def parser(fp: str) -> set[tuple[int, int]]:
    """
    Parses the input
    """

    with open(fp, 'r', encoding="utf-8") as f:
        lines = f.readlines()

    lines = [line.strip("\n") for line in lines]

    points_positions = set()
    for y, line in enumerate(lines):
        for x, c in enumerate(line):
            if c == '#':
                points_positions.add((x, y))

    return points_positions


def solver(fp: str, check_square) -> int:
    """
    Common solver for part 1 & 2
    Returns the number of squares found according to the helper function
    provided
    """

    points_positions = parser(fp)
    ordered_point_positions = sorted(points_positions,
                                     key=lambda p: (p[1], p[0]))

    squares = set()
    for i, point_1 in enumerate(ordered_point_positions):
        for point_2 in ordered_point_positions[i + 1:]:

            square = check_square(point_1,
                                  point_2,
                                  points_positions)
            if square:
                squares.add(square)

    return len(squares)


def part1(fp: str) -> int:
    """
    Solves Part 1
    """
    def check_square(point_1: tuple[int, int],
                     point_2: tuple[int, int],
                     points_positions: set[tuple[int, int]]) -> \
            None | frozenset:

        x, y = point_1
        z, t = point_2

        if x != z:
            return False

        dy = t - y
        if dy == 0:
            return False
        assert dy > 0

        point_3 = (x + dy, y)
        point_4 = (z + dy, t)
        if point_3 in points_positions and point_4 in points_positions:
            return frozenset((point_1, point_2, point_3, point_4))

        return False

    return solver(fp, check_square)


def part2(fp):
    """
    Solves Part 2
    """
    def check_square(point_1: tuple[int, int],
                     point_2: tuple[int, int],
                     points_positions: set[tuple[int, int]]) -> \
            None | frozenset:

        x, y = point_1
        z, t = point_2

        dx = z - x
        dy = t - y

        candidates = [
            ((x - dy, y + dx), (z - dy, t + dx)),
            ((x + dy, y - dx), (z + dy, t - dx))
        ]

        for point_3, point_4 in candidates:
            if point_3 in points_positions and point_4 in points_positions:
                return frozenset((point_1, point_2, point_3, point_4))

        return False

    return solver(fp, check_square)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
