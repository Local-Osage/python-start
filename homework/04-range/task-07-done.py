a = int(input())
d = int(input())
n = int(input())

total = 0
stop = a + d * n
for km in range(a, stop, d):
    total += km

print(f"Всего: {total} км")