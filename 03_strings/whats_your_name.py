"""What's Your Name?
https://www.hackerrank.com/challenges/whats-your-name/problem
Subdomain: Strings | Difficulty: Easy

Plain string formatting with an f-string.
"""


def print_full_name(first, last):
    print(f"Hello {first} {last}! You just delved into python.")


if __name__ == "__main__":
    first_name = input()
    last_name = input()
    print_full_name(first_name, last_name)
