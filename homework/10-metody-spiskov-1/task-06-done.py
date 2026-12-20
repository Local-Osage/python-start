n = int(input())
prices = [int(input()) for _ in range(n)]
new_price = int(input())

pos = len(prices)
for i in range(len(prices)):
    if new_price < prices[i]:
        pos = i
        break

prices.insert(pos, new_price)
print(prices)