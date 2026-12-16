"""Finding the percentage
https://www.hackerrank.com/challenges/finding-the-percentage/problem
Subdomain: Basic Data Types | Difficulty: Easy

Store each student's marks in a dict and print the queried student's average
to two decimal places.
"""

if __name__ == "__main__":
    n = int(input())
    student_marks = {}
    for _ in range(n):
        name, *line = input().split()
        student_marks[name] = list(map(float, line))
    query_name = input()
    marks = student_marks[query_name]
    print(f"{sum(marks) / len(marks):.2f}")
