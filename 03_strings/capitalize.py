"""Capitalize!
https://www.hackerrank.com/challenges/capitalize/problem
Subdomain: Strings | Difficulty: Easy

Upper-case the first letter of every word. Split on a single space (not
split()) so runs of spaces survive, and do not use str.title(), which also
capitalizes letters after digits ("3g" -> "3G").
"""


def solve(s):
    return " ".join(word[:1].upper() + word[1:] for word in s.split(" "))


if __name__ == "__main__":
    print(solve(input()))
