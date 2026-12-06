"""
Advent of Code 2015 - Day 15
https://adventofcode.com/2015/day/15
"""

from functools import reduce

import sys
import re


def parser(fp: str) -> list[str]:
    """
    Parses the input
    """

    with open(fp, 'r', encoding="utf-8") as f:
        lines = f.readlines()

    lines = [
        [int(token) for token in re.split(r'[^-\d]', line.strip()) if token]
        for line in lines
    ]

    return lines


def score(ingredients: tuple[tuple[int, ...]], quantities: tuple[int]) -> int:
    """
    Returns the score of the list of ingredients
    """

    return reduce(
        lambda result, current: result * current,
        (max(0, prop) for prop in
         (
             sum(quantity * ingredient[i]
                 for quantity, ingredient in zip(quantities, ingredients))
             for i in range(4)
         )),
        1
    )


def get_calories(ingredients: tuple[tuple[int, ...]], quantities: tuple[int]) \
        -> int:
    """
    Return the calories of the list of ingredients
    """

    return sum(
        ingredient[4] * quantities[i] for i, ingredient in enumerate(ingredients)
    )


def solver(fp: str, tbsp_left: int, calorie_limit: int):
    """
    Solves both part 1 and part 2
    """

    ingredients = parser(fp)
    memory = {}

    def helper(quantities):
        """
        Recursivly calculates the best combination of ingredients
        """
        if tuple(quantities) in memory:
            return memory[tuple(quantities)]

        if sum(quantities) == tbsp_left:
            max_score = score(ingredients, quantities) if \
                get_calories(ingredients, quantities) == calorie_limit else 0

        elif sum(quantities) > tbsp_left:
            return 0

        else:
            scores = []
            for i in range(len(quantities)):
                qnt = quantities.copy()
                qnt[i] += 1
                scores.append(helper(qnt))
            max_score = max(scores)

        memory[tuple(quantities)] = max_score
        return max_score

    return helper([0, 0, 0, 0])


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    return solver(fp, 100, float("inf"))


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    return solver(fp, 100, 500)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
