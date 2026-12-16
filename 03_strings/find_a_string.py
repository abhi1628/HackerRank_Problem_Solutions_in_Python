"""Find a string
https://www.hackerrank.com/challenges/find-a-string/problem
Subdomain: Strings | Difficulty: Easy

Count occurrences of sub_string, overlaps included. str.count() would miss
overlapping matches ("CDC" appears twice in "ABCDCDC"), so slide a window.
"""


def count_substring(string, sub_string):
    width = len(sub_string)
    return sum(1 for i in range(len(string) - width + 1) if string[i : i + width] == sub_string)


if __name__ == "__main__":
    string = input().strip()
    sub_string = input().strip()
    print(count_substring(string, sub_string))
