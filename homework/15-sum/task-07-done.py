n = int(input())
temps = [int(input()) for _ in range(n)]

avg = sum(temps) / n
count = sum(1 for t in temps if t > avg)

print("Дней теплее среднего:", count)