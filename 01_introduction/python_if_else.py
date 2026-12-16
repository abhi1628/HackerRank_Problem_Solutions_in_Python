"""Python If-Else
https://www.hackerrank.com/challenges/py-if-else/problem
Subdomain: Introduction | Difficulty: Easy

Odd numbers are always "Weird". Even numbers are "Weird" only in the
inclusive range 6..20.
"""


def classify(n):
    if n % 2 == 1 or 6 <= n <= 20:
        return "Weird"
    return "Not Weird"


if __name__ == "__main__":
    print(classify(int(input().strip())))
