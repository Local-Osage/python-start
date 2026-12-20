n = int(input())
order1 = [int(input()) for _ in range(n)]
order2 = [int(input()) for _ in range(n)]

if order1 == order2:
    print("Заказы совпадают")
else:
    print("Заказы различаются")