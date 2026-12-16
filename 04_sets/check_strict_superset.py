"""Check Strict Superset
https://www.hackerrank.com/challenges/py-check-strict-superset/problem
Subdomain: Sets | Difficulty: Easy

A is a strict superset of B when it contains every element of B and at least
one more. `a > b` checks both; issuperset() alone would accept a == b.
"""


def is_strict_superset(a, others):
    return all(a > other for other in others)


if __name__ == "__main__":
    a = set(input().split())
    others = [set(input().split()) for _ in range(int(input()))]
    print(is_strict_superset(a, others))
