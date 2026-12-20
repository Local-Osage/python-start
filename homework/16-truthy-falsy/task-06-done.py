n = int(input())
stock = [int(input()) for _ in range(n)]

empty = sum(1 for s in stock if s == 0)
print("Закончились позиций:", empty)