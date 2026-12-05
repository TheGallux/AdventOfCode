"""
Advent of Code 2015 - Day 11
https://adventofcode.com/2015/day/11
"""

import re
import sys


def parser(fp: str) -> list[int]:
    """
    Parses the input
    """

    with open(fp, 'r', encoding="utf-8") as f:
        line = f.readline().strip()

    return [ord(c) - ord('a') for c in line]


def solver(password: list[int]) -> list[int]:
    """
    Solves both part by taking a password and outputting the next valid one
    """
    def is_secure(password: list[int]) -> bool:
        """
        Checks if a password considered secure
        """

        def has_increasing_straight(password: list[int]) -> bool:
            """
            Checks if the password have three consecutive characters
            """
            for i in range(len(password) - 2):
                if password[i] + 2 == password[i + 1] + 1 == password[i + 2]:
                    return True

            return False

        def contains_iol(password: list[int]) -> bool:
            """
            Checks if a string contains 'i', 'o', 'l'
            """
            return any(c in password for c in
                       (ord('i') - ord('a'),
                        ord('o') - ord('a'),
                        ord('l') - ord('a')))

        def has_two_combos(password: list[int]) -> bool:
            """
            Checks if a password contains a least 2-lenght combos
            """
            password_str = ''.join(chr(c + ord('a')) for c in password)
            return bool(re.search(r'(.)\1.*(.)\2', password_str))

        return (
            has_increasing_straight(password) and
            not contains_iol(password) and
            has_two_combos(password)
        )

    def increment_password(password: list[int]) -> list[int]:
        """
        Takes a password and outputs the increased password
        """

        password = password.copy()

        for i in range(len(password) - 1, -1, -1):
            password[i] = (password[i] + 1) % 26

            if password[i] != 0:
                break

        return password

    password = increment_password(password)
    while not is_secure(password):
        password = increment_password(password)

    return password


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    line = parser(fp)

    return ''.join(map(lambda x: chr(x + ord('a')), solver(line)))


def part2(fp: str) -> int:
    """
    Solves Part 2
    """

    line = parser(fp)

    return ''.join(map(lambda x: chr(x + ord('a')), solver(solver(line))))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
