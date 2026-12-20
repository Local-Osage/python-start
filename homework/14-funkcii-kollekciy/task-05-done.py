n = int(input())
statuses = [input() for _ in range(n)]

if n == 0:
    print("Заказов нет")
elif all(s == "да" for s in statuses):
    print("Все заказы оплачены")
else:
    print("Есть неоплаченные заказы")