n = int(input())
count = 0
for _ in range(n):
    if int(input()) == 5:
        count += 1
print(f"Пятерок: {count}")