"""Mutations
https://www.hackerrank.com/challenges/python-mutations/problem
Subdomain: Strings | Difficulty: Easy

Strings are immutable, so build a new one from two slices and the new
character.
"""


def mutate_string(string, position, character):
    return string[:position] + character + string[position + 1 :]


if __name__ == "__main__":
    s = input()
    i, c = input().split()
    print(mutate_string(s, int(i), c))
