"""sWAP cASE
https://www.hackerrank.com/challenges/swap-case/problem
Subdomain: Strings | Difficulty: Easy

str.swapcase() does exactly this. The manual loop below is kept to show the
idea; both give the same result.
"""


def swap_case(s):
    return s.swapcase()


def swap_case_manual(s):
    return "".join(ch.lower() if ch.isupper() else ch.upper() for ch in s)


if __name__ == "__main__":
    print(swap_case(input()))
