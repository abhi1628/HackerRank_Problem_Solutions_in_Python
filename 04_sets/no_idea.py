"""No Idea!
https://www.hackerrank.com/challenges/no-idea/problem
Subdomain: Sets | Difficulty: Medium

Happiness is +1 for every array element in set A and -1 for every element in
set B. Set membership is O(1), so the whole scan is O(n).
True - False == 1 and False - True == -1, which keeps the sum short.
"""


def happiness(array, liked, disliked):
    return sum((x in liked) - (x in disliked) for x in array)


if __name__ == "__main__":
    input()  # n and m are not needed
    array = input().split()
    liked = set(input().split())
    disliked = set(input().split())
    print(happiness(array, liked, disliked))
