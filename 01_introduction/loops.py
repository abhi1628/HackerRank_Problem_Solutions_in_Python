"""Loops
https://www.hackerrank.com/challenges/python-loops/problem
Subdomain: Introduction | Difficulty: Easy

Print i*i for every i in 0..n-1.
"""

if __name__ == "__main__":
    n = int(input())
    for i in range(n):
        print(i * i)
