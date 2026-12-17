"""
Advent of Code 2015 - Day 23
https://adventofcode.com/2015/day/23
"""

import re
import sys


def parser(fp: str) -> list[str]:
    """
    Parses the input
    """

    def parse_int(val: str) -> int | str:
        try:
            return int(val)
        except (ValueError, TypeError):
            return val

    with open(fp, 'r', encoding="utf-8") as f:
        lines = [line.strip() for line in f.readlines()]

    patterns = [
        re.compile(r"(hlf) ([^\s]+)"),
        re.compile(r"(tpl) ([^\s]+)"),
        re.compile(r"(inc) ([^\s]+)"),
        re.compile(r"(jmp) ([\+-]\d+)"),
        re.compile(r"(jie) ([^\s]+), ([\+-]\d+)"),
        re.compile(r"(jio) ([^\s]+), ([\+-]\d+)"),
    ]

    parsed = []
    for line in lines:
        for pattern in patterns:
            match = pattern.fullmatch(line)

            if match is None:
                continue

            parsed.append(tuple(map(parse_int, match.groups())))

    return parsed


def solver(instructions, memory: dict[str, int]) -> int:
    """
    Solves either Part 1 or Part 2.
    """

    counter = 0
    while counter < len(instructions):
        inst = instructions[counter]

        if inst[0] == "hlf":
            memory[inst[1]] //= 2

        elif inst[0] == "tpl":
            memory[inst[1]] *= 3

        elif inst[0] == "inc":
            memory[inst[1]] += 1

        elif inst[0] == "jmp":
            counter += inst[1]
            continue

        elif inst[0] == "jie":
            if memory[inst[1]] % 2 == 0:
                counter += inst[2]
                continue

        elif inst[0] == "jio":
            if memory[inst[1]] == 1:
                counter += inst[2]
                continue

        counter += 1

    return memory


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    instructions = parser(fp)

    memory = {}
    for inst in instructions:
        if inst[0] == "jmp":
            continue

        memory[inst[1]] = 0

    return solver(instructions, memory)['b']


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    instructions = parser(fp)

    memory = {}
    for inst in instructions:
        if inst[0] == "jmp":
            continue

        memory[inst[1]] = 0

    memory['a'] = 1

    return solver(instructions, memory)['b']


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
