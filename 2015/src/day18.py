"""
Advent of Code 2015 - Day 18
https://adventofcode.com/2015/day/18
"""

import sys


def parser(fp: str) -> list[str]:
    """
    Parses the input
    """

    with open(fp, 'r', encoding="utf-8") as f:
        lines = f.readlines()

    lines = [[c == '#' for c in line.strip()] for line in lines]

    return lines


def simulate_game_of_life(grid: list[list[bool]]) -> list[list[bool]]:
    """
    Simulates the Conway Game of life.
    (https://en.wikipedia.org/wiki/Conway's_Game_of_Life)
    Takes a grid an input and outputs one iteration.
    """

    def get_neighbours(x: int, y: int) -> int:
        """
        Takes a Game of Life grid and outputs the number of neighbours around
        a cell.
        """
        neighbour = 0
        for dx in range(-1, 2):
            for dy in range(-1, 2):
                if (dx == 0 and dy == 0) or (y + dy < 0) or (x + dx < 0):
                    continue

                try:
                    if grid[y + dy][x + dx]:
                        neighbour += 1
                except IndexError:
                    pass

        return neighbour

    new_grid = [[False] * len(grid[0]) for _ in range(len(grid))]
    for i, row in enumerate(grid):
        for j, cell in enumerate(row):
            neighbours = get_neighbours(j, i)

            new_grid[i][j] = (cell and neighbours in (2, 3)) or \
                (not grid[i][j] and neighbours == 3)

    return new_grid


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    lines = parser(fp)

    for _ in range(100):
        lines = simulate_game_of_life(lines)

    return sum(sum(row) for row in lines)


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    lines = parser(fp)

    def set_corners_on(grid: list[list[bool]]) -> None:
        """
        Takes a grid as input and set corners on as a side effect.
        """
        for x, y in ((0, 0), (0, -1), (-1, 0), (-1, -1)):
            grid[y][x] = True

    set_corners_on(lines)

    for _ in range(100):
        lines = simulate_game_of_life(lines)

        set_corners_on(lines)

    return sum(sum(row) for row in lines)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
