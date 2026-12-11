"""
Advent of Code 2025 - Day 7
https://adventofcode.com/2025/day/7
"""

import sys

import heapq


def parser(fp: str) -> list[str]:
    """
    Parses the input
    """

    with open(fp, 'r', encoding="utf-8") as f:
        lines = [list(line.strip()) for line in f.readlines()]

    return lines


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    data = parser(fp)

    counter = 0
    priority_queue = [(1, data[0].index('S'))]
    while priority_queue:
        height, index = heapq.heappop(priority_queue)

        if height >= len(data):
            continue

        if (data[height][index] == '|' or data[height][index] == '.'):
            data[height][index] = '|'
            heapq.heappush(priority_queue, (height + 1, index))

        elif data[height][index] == '&':
            continue

        else:  # ie we have a splitter which has not been met yet
            counter += 1
            data[height][index] = '&'

            if index - 1 > 0:
                data[height][index - 1] = '|'
                heapq.heappush(priority_queue, (height, index - 1))

            if index + 1 < len(data[0]):
                data[height][index + 1] = '|'
                heapq.heappush(priority_queue, (height, index + 1))

    return counter


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    data = parser(fp)

    memo = {}
    for i, row in enumerate(data):
        for j in range(len(data[0])):
            if row[j] == '^':
                memo[(i, j)] = -1

    def count_size(index: int, height: int) -> int:
        if index >= len(data):
            return 1

        if data[index][height] == '.':
            return count_size(index + 1, height)

        if memo[(index, height)] != -1:
            return memo[(index, height)]

        memo[(index, height)] = 0
        if height - 1 >= 0:
            memo[(index, height)] = count_size(index + 1, height - 1)
        if height + 1 < len(data[0]):
            memo[(index, height)] += count_size(index + 1, height + 1)

        return memo[(index, height)]

    return count_size(1, data[0].index('S'))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
