"""
Advent of Code 2015 - Day 9
https://adventofcode.com/2015/day/9
"""

import sys
import re
from itertools import combinations


def parser(fp: str) -> list[list[int]]:
    """
    Parses the input
    """

    with open(fp, 'r', encoding="utf-8") as f:
        lines = f.readlines()

    lines = [
        [token for token in re.split(r'\s|=|to', line.strip()) if token]
        for line in lines
    ]

    cities = {
        city: i for i, city in enumerate(set(
            x for xs in [[src, dest] for src, dest, _ in lines] for x in xs))
    }

    graph = [[float("inf")] * len(cities) for _ in range(len(cities))]

    for src, dest, dist in lines:
        src, dest, dist = cities[src], cities[dest], int(dist)
        graph[src][dest] = dist
        graph[dest][src] = dist

    return graph


def held_karp(graph: list[list[int]], cmp) -> int:
    """
    Finds the shortest / longuest hamiltonian path of the graph given as input
    """

    n = len(graph)
    g = {}

    for k in range(n):
        g[(frozenset([k]), k)] = 0

    for s in range(2, n + 1):
        for visited in combinations(range(n), s):
            visited = frozenset(visited)

            for k in visited:
                prev = visited - {k}

                g[(visited, k)] = cmp(g[(prev, m)] + graph[m][k] for m in prev)

    visited = frozenset(range(n))
    return cmp(g[(visited, k)] for k in visited)


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    graph = parser(fp)

    return held_karp(graph, min)


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    graph = parser(fp)

    return held_karp(graph, max)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
