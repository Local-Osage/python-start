n = int(input())
checks = [int(input()) for _ in range(n)]

if n == 0:
    print("Чеков нет")
else:
    avg = sum(checks) / n
    print(f"Средний чек: {avg:.2f}")