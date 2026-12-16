"""Print Function
https://www.hackerrank.com/challenges/python-print/problem
Subdomain: Introduction | Difficulty: Easy

Print 123...n on one line without building a string: unpack the range and
use an empty separator.
"""

if __name__ == "__main__":
    n = int(input())
    print(*range(1, n + 1), sep="")
