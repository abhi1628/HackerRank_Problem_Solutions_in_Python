"""Set .add()
https://www.hackerrank.com/challenges/py-set-add/problem
Subdomain: Sets | Difficulty: Easy

Count distinct country stamps: add every line to a set and print its size.
"""

if __name__ == "__main__":
    stamps = set()
    for _ in range(int(input())):
        stamps.add(input().strip())
    print(len(stamps))
