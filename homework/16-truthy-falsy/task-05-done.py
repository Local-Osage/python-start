n = int(input())
lines = [input() for _ in range(n)]

filled = sum(1 for line in lines if line)
print("Заполнено:", filled)