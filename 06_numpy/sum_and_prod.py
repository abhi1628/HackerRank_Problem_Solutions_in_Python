"""Sum and Prod
https://www.hackerrank.com/challenges/np-sum-and-prod/problem
Subdomain: Numpy | Difficulty: Easy

Sum down the columns (axis 0), then multiply the column sums together.
"""

import numpy as np

if __name__ == "__main__":
    n, m = map(int, input().split())
    a = np.array([input().split() for _ in range(n)], int)
    print(np.prod(np.sum(a, axis=0)))
