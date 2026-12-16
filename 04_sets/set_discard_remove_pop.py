"""Set .discard(), .remove() & .pop()
https://www.hackerrank.com/challenges/py-set-discard-remove-pop/problem
Subdomain: Sets | Difficulty: Easy

Apply each command to the set and print the sum of what is left.
remove() raises KeyError for a missing value, discard() does not.
"""

if __name__ == "__main__":
    input()  # n is not needed
    s = set(map(int, input().split()))
    for _ in range(int(input())):
        command, *args = input().split()
        getattr(s, command)(*map(int, args))
    print(sum(s))
