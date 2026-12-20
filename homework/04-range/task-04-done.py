prices = [120, 80, 450, 45, 990, 300, 75]
total = 0
for i in range(0, len(prices), 2):
    print(prices[i])
    total += prices[i]
print("Сумма:", total)