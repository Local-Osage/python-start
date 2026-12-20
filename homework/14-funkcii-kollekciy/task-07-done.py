n = int(input())
stocks = [int(input()) for _ in range(n)]

empty = [i for i in range(n) if stocks[i] == 0]

if empty:
    for pos in empty:
        print(pos)
else:
    print("Нет пустых мест")