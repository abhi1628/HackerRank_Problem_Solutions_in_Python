"""Min and Max
https://www.hackerrank.com/challenges/np-min-and-max/problem
Subdomain: Numpy | Difficulty: Easy

Minimum of each row (axis 1), then the maximum of those minimums.
"""

import numpy as np

if __name__ == "__main__":
    n, m = map(int, input().split())
    a = np.array([input().split() for _ in range(n)], int)
    print(np.max(np.min(a, axis=1)))
