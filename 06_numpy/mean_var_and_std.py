"""Mean, Var, and Std
https://www.hackerrank.com/challenges/np-mean-var-and-std/problem
Subdomain: Numpy | Difficulty: Easy

Mean along axis 1, variance along axis 0, standard deviation over the whole
array. The std is rounded to 11 digits to match HackerRank's expected output.
"""

import numpy as np

if __name__ == "__main__":
    n, m = map(int, input().split())
    a = np.array([input().split() for _ in range(n)], int)
    print(np.mean(a, axis=1))
    print(np.var(a, axis=0))
    print(round(np.std(a), 11))
