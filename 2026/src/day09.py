"""
Advent of Code 2026 - Day 9
https://adventofcode.com/2026/day/9
"""

import copy
import sys

DIRECTIONS = {
    (-1, 0), (1, 0), (0, -1), (0, 1)
}

PIPES = {
    '|': {(1, 0), (-1, 0)},
    '-': {(0, 1), (0, -1)},
    'F': {(1, 0), (0, 1)},
    '7': {(1, 0), (0, -1)},
    'J': {(-1, 0), (0, -1)},
    'L': {(-1, 0), (0, 1)},
    '#': set(),
}

COSTS = {
    '.': 0,
    '#': 0,
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}


def apply_constraints(board: list[list[str | set[str]]], boundaries: bool) \
        -> bool:
    """
    Takes a board and applies every transformation it can once.
    """

    h, w = len(board), len(board[0])
    changed = False
    for i in range(h):
        for j in range(w):

            if isinstance(board[i][j], str):
                continue

            possible = board[i][j]

            if boundaries:
                for dy, dx in DIRECTIONS:
                    ni, nj = i + dy, j + dx

                    if not (0 <= ni < h and 0 <= nj < w):
                        possible = {
                            p for p in possible
                            if (dy, dx) not in PIPES[p]
                        }

            for dy, dx in DIRECTIONS:
                if not (0 <= i + dy < h and 0 <= j + dx < w):
                    continue

                neighbour = board[i + dy][j + dx]

                if not isinstance(neighbour, str):
                    continue

                connects_back = (-dy, -dx) in PIPES[neighbour]

                possible = {
                    p for p in possible
                    if ((dy, dx) in PIPES[p]) == connects_back
                }

            if possible != board[i][j]:
                changed = True

            board[i][j] = possible

            if len(possible) == 1:
                board[i][j] = next(iter(possible))

    return changed


def parser(fp: str) -> list[list[str | set[str]]]:
    """
    Parses the input
    """

    with open(fp, 'r', encoding="utf-8") as f:
        lines = [line.strip() for line in f.readlines()]

    data = [
        [
            c if c != '.' else set(PIPES.keys() - {'#'})
            for c in row
        ]
        for row in lines
    ]

    apply_constraints(data, True)

    return data


def propagate(board: list[str | set[str]]) -> list[str | set[str]]:
    """
    Solves part 1
    """

    while apply_constraints(board, False):
        pass

    return board


def is_single_cycle(board):
    """
    Returns whether or not a cycle in unique in the board
    """

    h, w = len(board), len(board[0])

    traces = {(y, x) for y in range(h) for x in range(w) if board[y][x] != '#'}

    if not traces:
        return False

    visited = set()
    stack = [next(iter(traces))]

    while stack:
        y, x = stack.pop()

        if (y, x) in visited:
            continue

        visited.add((y, x))

        for dy, dx in PIPES[board[y][x]]:
            stack.append((y + dy, x + dx))

    return visited == traces


def has_premature_cycle(board):
    """
    Detects if a board have a cycle which isn't an hamiltonian one.
    Allows pruning.
    """

    h, w = len(board), len(board[0])
    visited = set()

    for y in range(h):
        for x in range(w):
            if (y, x) in visited or isinstance(board[y][x], set):
                continue

            if board[y][x] == '#':
                continue

            stack = [(y, x)]
            component = set()

            while stack:
                cy, cx = stack.pop()

                if (cy, cx) in component:
                    continue

                component.add((cy, cx))
                visited.add((cy, cx))

                for dy, dx in PIPES[board[cy][cx]]:
                    if not (0 <= cy + dy < h and 0 <= cx + dx < w):
                        continue

                    neighbour = board[cy + dy][cx + dx]

                    if isinstance(neighbour, str) and neighbour != '#' and \
                            (-dy, -dx) in PIPES[neighbour]:
                        stack.append((cy + dy, cx + dx))

            edges = sum(
                1 for cy, cx in component for dy, dx in PIPES[board[cy][cx]]
                if (cy + dy, cx + dx) in component
            ) // 2

            if edges >= len(component) and len(component) < \
                    sum(cell != '#' for row in board for cell in row):
                return True

    return False


def solve(board: list[str | set[str]]) -> list[str | set[str]]:
    """
    Solves part 2
    """

    board = copy.deepcopy(board)
    board = propagate(board)

    if has_premature_cycle(board):
        return None

    flattened = [cell for row in board for cell in row]

    if any(isinstance(cell, set) and len(cell) == 0 for cell in flattened):
        return None

    if all(isinstance(cell, str) for cell in flattened):
        single_cycle = is_single_cycle(board)

        if single_cycle:
            return board
        return None

    cell_index = flattened.index(
        min(
            flattened,
            key=lambda c: float("inf") if isinstance(c, str) else len(c)
        )
    )
    cell_y, cell_x = cell_index // len(board), cell_index % len(board)
    cell = board[cell_y][cell_x]
    assert isinstance(cell, set) and len(cell) != 0

    new_board = copy.deepcopy(board)
    for candidate in cell:
        new_board[cell_y][cell_x] = candidate

        result = solve(new_board)
        if result is not None:
            return result

    return None


def cost_to_print(board: list[list[str]]):
    """
    Returns the cost to print a board
    """

    total_cost = 0
    for i, row in enumerate(board):
        for j, c in enumerate(row):
            if not isinstance(c, str):
                continue

            total_cost += COSTS[c] * (1 + 1000 * j + i)

    return total_cost


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    board = parser(fp)

    board = propagate(board)

    return cost_to_print(board)


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    board = parser(fp)
    board = solve(board)

    return cost_to_print(board)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
