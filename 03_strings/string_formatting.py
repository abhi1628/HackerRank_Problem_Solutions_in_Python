"""String Formatting
https://www.hackerrank.com/challenges/python-string-formatting/problem
Subdomain: Strings | Difficulty: Easy

Print 1..n in decimal, octal, hexadecimal (upper case) and binary. Every
column is right-aligned to the width of n in binary.
"""


def print_formatted(number):
    width = len(f"{number:b}")
    for i in range(1, number + 1):
        print(f"{i:{width}d} {i:{width}o} {i:{width}X} {i:{width}b}")


if __name__ == "__main__":
    print_formatted(int(input()))
