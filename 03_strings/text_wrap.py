"""Text Wrap
https://www.hackerrank.com/challenges/text-wrap/problem
Subdomain: Strings | Difficulty: Easy

textwrap.fill() splits the text into lines of at most max_width characters
and joins them with newlines.
"""

import textwrap


def wrap(string, max_width):
    return textwrap.fill(string, max_width)


if __name__ == "__main__":
    string = input()
    max_width = int(input())
    print(wrap(string, max_width))
