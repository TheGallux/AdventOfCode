"""
Advent of Code 2026 - Day 7
https://adventofcode.com/2026/day/7
"""

import re
import sys


def parser(fp: str) -> list[tuple[str, int, int]
                            | tuple[str, int, int, str]
                            | tuple[str, str, str]]:
    """
    Parses the input
    """

    def try_int_parse(token: str) -> str | int:
        try:
            return int(token)

        except ValueError:
            return token

    with open(fp, 'r', encoding="utf-8") as f:
        lines = [line.strip() for line in f.readlines()]

    patterns = [
        re.compile(r"([A-Z]+) is at (\d+),(\d+)"),
        re.compile(r"([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)"),
        re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)"),
    ]

    locations = []
    for line in lines:
        for pattern in patterns:
            match = pattern.match(line)

            if bool(match):
                locations.append(tuple(try_int_parse(token)
                                       for token in match.groups()))

    return locations


def create_graph(locations):
    """
    Creates a graph with all the nodes found in input
    """
    nodes = set()
    for location in locations:
        for v in location:
            if not isinstance(v, str):
                continue

            nodes.add(v)

    graph = {
        node: {
            "position": None,
            "rules": set(),
        }
        for node in nodes
    }

    return graph


def type_checker(lst: list, types: list) -> bool:
    """
    Takes a list of values and a list of types, return if each value is the
    type of the corresponding index
    """
    return len(lst) == len(types) and \
        all(isinstance(*e) for e in zip(lst, types))


def populate_graph(graph, locations):
    """
    Takes an empty graph and fills it with the given input
    """

    types = [[str, int, int], [str, int, int, str], [str, str, str]]
    for location in locations:

        if type_checker(location, types[0]):
            node, x, y = location

            graph[node]["position"] = (x, y)

        elif type_checker(location, types[1]):
            node_1, x, y, node_2 = location

            for i, (node, other_node) in enumerate(((node_1, node_2),
                                                    (node_2, node_1))):
                graph[node]["rules"].add(((-1) ** i * x,
                                          (-1) ** i * y,
                                          other_node))

        elif type_checker(location, types[2]):
            node_1, node_2, node_3 = location

            for node in (node_1, node_2, node_3):
                graph[node]["rules"].add((node_2, node_3))

        else:
            raise ValueError(f"Can't parse line {location}!")


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    locations = parser(fp)
    graph = create_graph(locations)
    populate_graph(graph, locations)

    types = [[int, int, str], [str, str]]

    def get_position(target: str, visited: set[str]) -> tuple[int, int] | None:
        """
        Computes the position of the node
        """

        if target in visited:
            return None

        node = graph[target]
        visited = visited.copy()
        visited.add(target)

        if node["position"] is not None:
            return node["position"]

        for rule in node["rules"]:
            if type_checker(rule, types[0]):
                dx, dy, node_1 = rule

                coords = get_position(node_1, visited)
                if coords is None:
                    continue

                position = (coords[0] + dx, coords[1] + dy)

            elif type_checker(rule, types[1]):
                node_1, node_2 = rule

                if target in rule:
                    continue

                coords_1 = get_position(node_1, visited)
                if coords_1 is None:
                    continue

                coords_2 = get_position(node_2, visited)
                if coords_2 is None:
                    continue

                position = ((coords_1[0] + coords_2[0]) // 2,
                            (coords_1[1] + coords_2[1]) // 2)
                break

            else:
                raise ValueError(f"Line {rule} have been wrongly formated!")

        try:
            graph[target]["position"] = position
            return position

        except NameError:
            return None

    return ','.join(map(str, get_position("SHOVEL", set())))


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    return None  # TODO: Solve it


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
