n = int(input())
purchase = [int(input()) for _ in range(n)]

del purchase[-1]
print(purchase)