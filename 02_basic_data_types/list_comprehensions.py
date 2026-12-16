"""List Comprehensions
https://www.hackerrank.com/challenges/list-comprehensions/problem
Subdomain: Basic Data Types | Difficulty: Easy

All [i, j, k] with 0 <= i <= x, 0 <= j <= y, 0 <= k <= z whose sum is not n,
in lexicographic order (which nested loops give for free).
"""


def coordinates(x, y, z, n):
    return [
        [i, j, k]
        for i in range(x + 1)
        for j in range(y + 1)
        for k in range(z + 1)
        if i + j + k != n
    ]


if __name__ == "__main__":
    x = int(input())
    y = int(input())
    z = int(input())
    n = int(input())
    print(coordinates(x, y, z, n))
