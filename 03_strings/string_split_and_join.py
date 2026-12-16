"""String Split and Join
https://www.hackerrank.com/challenges/python-string-split-and-join/problem
Subdomain: Strings | Difficulty: Easy

Split on spaces and join the pieces with hyphens.
"""


def split_and_join(line):
    return "-".join(line.split(" "))


if __name__ == "__main__":
    print(split_and_join(input()))
