"""
Advent of Code 2015 - Day 14
https://adventofcode.com/2015/day/14
"""

import sys
import re


def parser(fp: str) -> list[str]:
    """
    Parses the input
    """

    with open(fp, 'r', encoding="utf-8") as f:
        lines = f.readlines()

    lines = [
        [int(token) for token in re.split(r'[^\d]', line.strip()) if token]
        for line in lines
    ]

    return lines


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    def travelled(reindeer: tuple[int, int, int], seconds: int):
        """
        Outputs the travelled distance of a reindeer in seconds `seconds`
        """
        seconds_elapsed = 0
        distance_travelled = 0
        while True:
            for _ in range(reindeer[1]):
                seconds_elapsed += 1
                if seconds_elapsed > seconds:
                    break

                distance_travelled += reindeer[0]

            else:
                seconds_elapsed += reindeer[2]
                continue
            break

        return distance_travelled

    lines = parser(fp)

    return max(map(lambda reindeer: travelled(reindeer, 2503), lines))


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    lines = parser(fp)

    reindeers = [[0, time_to_run, 0] for _, time_to_run, _ in lines]
    points = [0] * len(lines)

    for _ in range(2503):
        for i, reindeer in enumerate(reindeers):
            if reindeer[1] > 0:
                reindeers[i][0] += lines[i][0]

                reindeers[i][1] -= 1
                if reindeer[1] == 0:
                    reindeers[i][2] = lines[i][2]

            else:
                reindeers[i][2] -= 1
                if reindeer[2] == 0:
                    reindeers[i][1] = lines[i][1]

        distance_1st = max(reindeers, key=lambda x: x[0])[0]
        for i, reindeer in enumerate(reindeers):
            if reindeer[0] == distance_1st:
                points[i] += 1

    return max(points)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
