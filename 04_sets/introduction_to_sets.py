"""Introduction to Sets
https://www.hackerrank.com/challenges/py-introduction-to-sets/problem
Subdomain: Sets | Difficulty: Easy

Average of the distinct heights: turn the list into a set first.
"""


def average(array):
    distinct = set(array)
    return round(sum(distinct) / len(distinct), 3)


if __name__ == "__main__":
    input()  # n is not needed
    arr = list(map(int, input().split()))
    print(average(arr))
