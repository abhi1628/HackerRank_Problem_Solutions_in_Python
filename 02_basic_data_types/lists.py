"""Lists
https://www.hackerrank.com/challenges/python-lists/problem
Subdomain: Basic Data Types | Difficulty: Easy

Every command except `print` has the same name as a list method, so the
method can be looked up with getattr instead of a long if/elif chain.
"""


def run_commands(lines):
    items = []
    output = []
    for line in lines:
        command, *args = line.split()
        if command == "print":
            output.append(str(items))
        else:
            getattr(items, command)(*map(int, args))
    return output


if __name__ == "__main__":
    n = int(input())
    lines = [input() for _ in range(n)]
    for row in run_commands(lines):
        print(row)
