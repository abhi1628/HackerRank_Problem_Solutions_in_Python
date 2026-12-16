"""Eye and Identity
https://www.hackerrank.com/challenges/np-eye-and-identity/problem
Subdomain: Numpy | Difficulty: Easy

np.eye(n, m) gives an n x m array with ones on the main diagonal.
set_printoptions(sign=" ") matches HackerRank's spacing.
"""

import numpy as np

if __name__ == "__main__":
    np.set_printoptions(sign=" ")
    n, m = map(int, input().split())
    print(np.eye(n, m))
