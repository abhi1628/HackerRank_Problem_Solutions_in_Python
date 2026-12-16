"""Find the Runner-Up Score!
https://www.hackerrank.com/challenges/find-second-maximum-number-in-a-list/problem
Subdomain: Basic Data Types | Difficulty: Easy

Remove duplicates with a set, then take the second largest value.
O(n log n), and it works no matter how many times the maximum repeats.
"""


def runner_up(scores):
    return sorted(set(scores))[-2]


if __name__ == "__main__":
    input()  # n is not needed
    arr = list(map(int, input().split()))
    print(runner_up(arr))
