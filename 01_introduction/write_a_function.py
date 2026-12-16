"""Write a function
https://www.hackerrank.com/challenges/write-a-function/problem
Subdomain: Introduction | Difficulty: Medium

Gregorian leap year: divisible by 4, except century years, which must also be
divisible by 400 (so 2000 is a leap year and 1900 is not).
"""


def is_leap(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


if __name__ == "__main__":
    year = int(input())
    print(is_leap(year))
