"""
Advent of Code 2025 - Day 6
https://adventofcode.com/2025/day/6
"""

import sys


def parser_part1(fp: str) -> list[list[int | str]]:
    """
    Parses the input for the first part of the problem
    """

    with open(fp, 'r', encoding="utf-8") as f:
        lines = [line.strip() for line in f.readlines()]

    lines = [
        [n for n in line.strip().split(" ") if n != '']
        for line in lines[:-1]
    ] + [[op for op in lines[-1].split(" ") if op != '']]

    return lines


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    data = parser_part1(fp)

    lines = ['' for _ in range(len(data[0]))]

    for j in range(len(data[0])):
        for i in range(len(data) - 1):
            lines[j] += data[i][j] + data[-1][j]

    return sum(eval(column[:-1]) for column in lines)


def parser_part2(fp: str) -> list[list[int | str]]:
    """
    Parses the input for the second part of the problem
    """

    with open(fp, 'r', encoding="utf-8") as f:
        lines = [line.replace('\n', '') for line in f.readlines()]

    ops = [o for o in lines[-1].split(" ") if o != '']
    lines = lines[:-1]

    empty_columns = [
        all(lines[k][j] == ' ' for k in range(len(lines)))
        for j in range(len(lines[0]))
    ]

    data = [['' for _ in range(len(lines))] for _ in range(len(ops))]
    for row in lines:
        j = 0
        c = 0
        r = 0
        while j < len(lines[0]):
            if empty_columns[j]:
                c += 1
                r = 0
                while j < len(lines[0]) and empty_columns[j]:
                    j += 1
                if j >= len(lines[0]):
                    break

            if row[j].isdigit():
                data[c][r] += row[j]
            r += 1

            j += 1

    data = [[digit for digit in line if digit != ''] for line in data]

    return data + [ops]


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    data = parser_part2(fp)

    for j in range(len(data) - 1):
        data[j] = data[-1][j].join(data[j])

    return sum(eval(column) for column in data[:-1])


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
