"""Designer Door Mat
https://www.hackerrank.com/challenges/designer-door-mat/problem
Subdomain: Strings | Difficulty: Easy

Row i of the top half has 2*i+1 copies of ".|." centered with "-". The bottom
half is the top half reversed, with WELCOME in the middle.
"""


def door_mat(n, m):
    top = [(".|." * (2 * i + 1)).center(m, "-") for i in range(n // 2)]
    return top + ["WELCOME".center(m, "-")] + top[::-1]


if __name__ == "__main__":
    n, m = map(int, input().split())
    print("\n".join(door_mat(n, m)))
