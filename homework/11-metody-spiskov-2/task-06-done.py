n = int(input())
items = [input() for _ in range(n)]
target = input()

pos = items.index(target) + 1
print("Позиция:", pos)