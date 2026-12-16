"""Text Alignment
https://www.hackerrank.com/challenges/text-alignment/problem
Subdomain: Strings | Difficulty: Easy

HackerRank gives this code with blanks; the task is to fill each blank with
rjust, ljust or center to draw the HackerRank logo.
"""

if __name__ == "__main__":
    thickness = int(input())  # must be an odd number
    c = "H"

    # Top cone
    for i in range(thickness):
        print((c * i).rjust(thickness - 1) + c + (c * i).ljust(thickness - 1))

    # Top pillars
    for _ in range(thickness + 1):
        print((c * thickness).center(thickness * 2) + (c * thickness).center(thickness * 6))

    # Middle belt
    for _ in range((thickness + 1) // 2):
        print((c * thickness * 5).center(thickness * 6))

    # Bottom pillars
    for _ in range(thickness + 1):
        print((c * thickness).center(thickness * 2) + (c * thickness).center(thickness * 6))

    # Bottom cone
    for i in range(thickness):
        print(
            (
                (c * (thickness - i - 1)).rjust(thickness)
                + c
                + (c * (thickness - i - 1)).ljust(thickness)
            ).rjust(thickness * 6)
        )
