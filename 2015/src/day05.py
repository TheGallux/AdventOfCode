"""
Advent of Code 2015 - Day 5
https://adventofcode.com/2015/day/5
"""

import sys
import re


def parser(fp: str) -> list[str]:
    """
    Parses the input
    """

    with open(fp, 'r', encoding="utf-8") as f:
        lines = f.readlines()

    lines = [line.strip().lower() for line in lines]

    return lines


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    def is_nice_string(string: str) -> bool:
        """
        Checks if a string is nice according to part 1 rules
        """

        def has_three_vowels(string: str) -> bool:
            """
            Checks if a string have at least three vowels
            """
            vowels_found = 0
            vowels = ["a", "e", "i", "o", "u"]

            for c in string:
                if c in vowels:
                    vowels_found += 1

                    if vowels_found >= 3:
                        return True

            return vowels_found >= 3

        def has_repeating_letter(string: str) -> bool:
            """
            Checks if a string got twice the same character in a row
            """
            return bool(re.search(r"(.)\1", string))

        def has_mean_combos(string: str) -> bool:
            """
            Checks if a string contains "ab", "bc", "pq" or "xy"
            """
            return bool(re.search(r"(ab|cd|pq|xy)", string))

        return (
            has_three_vowels(string) and
            has_repeating_letter(string) and
            not has_mean_combos(string)
        )

    lines = parser(fp)

    return len(list(filter(is_nice_string, lines)))


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    def is_nice_string(string: str) -> bool:
        """
        Checks if a string is nice according to part 2 rules
        """

        def has_duplicate_combo(string: str) -> bool:
            """
            Checks if a string have the same 2-letter combo (not overlapping)
            """
            return bool(re.search(r"(..).*\1", string))

        def has_repeating_letter_with_gap(string: str) -> bool:
            """
            Checks if a string have the ABA pattern
            """
            return bool(re.search(r"(.).\1", string))

        return (
            has_duplicate_combo(string) and
            has_repeating_letter_with_gap(string)
        )

    lines = parser(fp)

    return len(list(filter(is_nice_string, lines)))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
