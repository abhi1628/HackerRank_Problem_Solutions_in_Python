"""Tuples
https://www.hackerrank.com/challenges/python-tuples/problem
Subdomain: Basic Data Types | Difficulty: Easy

Build a tuple and print its hash.

Note: the expected answer depends on the interpreter. HackerRank's sample
output comes from Python 2 / PyPy, so submit this problem with the "PyPy 3"
language option. CPython 3 prints a different (but valid) number.
"""

if __name__ == "__main__":
    input()  # n is not needed
    t = tuple(map(int, input().split()))
    print(hash(t))
