n = int(input())
surnames = [input() for _ in range(n)]
grades = [int(input()) for _ in range(n)]

for i in range(n):
    print(f"{surnames[i]}: {grades[i]}")