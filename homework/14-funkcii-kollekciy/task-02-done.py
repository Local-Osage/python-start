n = int(input())
records = [input() for _ in range(n)]

for record in records[::-1]:
    print(record)