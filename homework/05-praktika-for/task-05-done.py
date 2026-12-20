n = int(input())
total = 0
for _ in range(n):
    amount = int(input())
    if amount % 2 == 0:
        total += amount
print("Сумма чётных", total)