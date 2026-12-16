"""Dot and Cross
https://www.hackerrank.com/challenges/np-dot-and-cross/problem
Subdomain: Numpy | Difficulty: Easy

For two square 2-D arrays, np.dot is the ordinary matrix product (same as
a @ b).
"""

import numpy as np

if __name__ == "__main__":
    n = int(input())
    a = np.array([input().split() for _ in range(n)], int)
    b = np.array([input().split() for _ in range(n)], int)
    print(np.dot(a, b))
