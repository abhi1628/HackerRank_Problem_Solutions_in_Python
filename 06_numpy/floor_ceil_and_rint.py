"""Floor, Ceil and Rint
https://www.hackerrank.com/challenges/floor-ceil-and-rint/problem
Subdomain: Numpy | Difficulty: Easy

np.rint rounds half to even (2.5 -> 2.0, 5.5 -> 6.0). set_printoptions(sign=" ")
reserves a space for the sign, matching HackerRank's expected format.
"""

import numpy as np

if __name__ == "__main__":
    np.set_printoptions(sign=" ")
    array = np.array(input().split(), float)
    print(np.floor(array))
    print(np.ceil(array))
    print(np.rint(array))
