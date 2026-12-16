"""Symmetric Difference
https://www.hackerrank.com/challenges/symmetric-difference/problem
Subdomain: Sets | Difficulty: Easy

Values in exactly one of the two sets (a ^ b), printed in ascending order.
"""

if __name__ == "__main__":
    input()
    a = set(map(int, input().split()))
    input()
    b = set(map(int, input().split()))
    print(*sorted(a ^ b), sep="\n")
