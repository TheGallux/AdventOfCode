"""
Advent of Code 2025 - Day 8
https://adventofcode.com/2025/day/8
"""

import sys


class DSU:
    """
    Disjoint Set Union (Union-Find) data structure.
    Supports efficient component merging and lookup.
    """

    def __init__(self, n: int) -> None:
        """
        Initializes n disjoint sets.
        """
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, x: int) -> int:
        """
        Returns the representative of x's component.
        """
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a: int, b: int) -> bool:
        """
        Merges two components; returns False if already connected.
        """
        pa, pb = self.find(a), self.find(b)

        if pa == pb:
            return False

        if self.size[pa] < self.size[pb]:
            pa, pb = pb, pa

        self.parent[pb] = pa
        self.size[pa] += self.size[pb]
        return True


def parser(fp: str) -> tuple[list[tuple[int, int, int]], int]:
    """
    Parses the input
    """

    with open(fp, 'r', encoding="utf-8") as f:
        lines = [
            list(map(int, line.strip().split(',')))
            for line in f.readlines()
        ]

    edges = []
    for i, (x1, y1, z1) in enumerate(lines):
        for j in range(i + 1, len(lines)):
            x2, y2, z2 = lines[j]
            distance = (x1 - x2)**2 + (y1 - y2)**2 + (z1 - z2)**2
            edges.append((distance, i, j))

    edges.sort(key=lambda e: e[0])

    return edges, lines


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    edges, lines = parser(fp)
    n = len(lines)
    tours = 10 if n == 20 else 1000

    dsu = DSU(n)
    for _, i, j in edges[:tours]:
        dsu.union(i, j)

    components = {}
    for i in range(n):
        p = dsu.find(i)
        components[p] = components.get(p, 0) + 1

    biggest = sorted(components.values())[-3:]
    return biggest[0] * biggest[1] * biggest[2]


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    edges, lines = parser(fp)

    dsu = DSU(len(lines))
    components = len(lines)

    for _, i, j in edges:
        if dsu.union(i, j):
            components -= 1

            if components == 1:
                return lines[i][0] * lines[j][0]

    raise RuntimeError("No soultion found for part 2!")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
