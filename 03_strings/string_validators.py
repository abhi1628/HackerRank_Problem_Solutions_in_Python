"""String Validators
https://www.hackerrank.com/challenges/string-validators/problem
Subdomain: Strings | Difficulty: Easy

For each check, print whether ANY character of the string passes it.
"""

CHECKS = (str.isalnum, str.isalpha, str.isdigit, str.islower, str.isupper)


def validate(s):
    return [any(check(ch) for ch in s) for check in CHECKS]


if __name__ == "__main__":
    for result in validate(input()):
        print(result)
