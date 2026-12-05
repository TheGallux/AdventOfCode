"""
Advent of Code 2026 - Day 5
https://adventofcode.com/2026/day/5
"""

from collections import deque
import sys


def parser(fp: str) -> list[str]:
    """
    Parses the input
    """

    with open(fp, 'r', encoding="utf-8") as f:
        lines = f.readline().strip().split()

    lines = [line[1:-1] for line in lines]

    return lines


def press(number, instruction, limit=False):
    """
    Apply an instruction to the displayed number
    """

    if instruction[0] == '*':
        result = number * int(instruction[1:])

    elif instruction[0] == '/':
        result = number // int(instruction[1:])

    elif "->" in instruction:
        n, m = instruction.split("->")
        result = int(str(number).replace(n, m))

    elif instruction == "oct":
        result = int(oct(number)[2:])

    elif instruction == "bksp":
        result = number // 10

    else:
        result = int(str(number) + instruction)

    if limit and len(str(result)) >= 5:
        return number

    return result


def solver(fp: str, max_presses: int, press_func) -> int:
    """
    Find and sum all reachable numbers
    """

    instructions_available = parser(fp)

    visited = {0}
    queue = deque([(0, 0)])

    while queue:
        result, depth = queue.popleft()

        if depth >= max_presses:
            continue

        for instruction in instructions_available:
            new_result = press_func(result, instruction)

            if new_result not in visited:
                visited.add(new_result)
                queue.append((new_result, depth + 1))

    return sum(visited)


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    return solver(
        fp,
        3,
        lambda result, instruction: press(result, instruction, limit=False)
    )


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    return solver(
        fp,
        float("inf"),
        lambda result, instruction: press(result, instruction, limit=True)
    )


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
