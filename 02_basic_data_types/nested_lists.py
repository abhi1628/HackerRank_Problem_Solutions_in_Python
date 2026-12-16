"""Nested Lists
https://www.hackerrank.com/challenges/nested-list/problem
Subdomain: Basic Data Types | Difficulty: Easy

Find the second lowest distinct grade, then print every student with that
grade in alphabetical order.
"""


def second_lowest(records):
    second = sorted({score for _, score in records})[1]
    return sorted(name for name, score in records if score == second)


if __name__ == "__main__":
    records = []
    for _ in range(int(input())):
        name = input()
        score = float(input())
        records.append([name, score])
    print("\n".join(second_lowest(records)))
