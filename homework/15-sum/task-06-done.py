n = int(input())
delays = [int(input()) for _ in range(n)]

if n == 0:
    print("Доставок нет")
else:
    late = sum(1 for d in delays if d > 0)
    percent = late / n * 100
    print(f"Просрочено: {percent:.2f}%")