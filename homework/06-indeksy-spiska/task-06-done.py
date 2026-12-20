sales = [int(input()) for _ in range(6)]
count = 0
for i in range(1, len(sales)):
    if sales[i] > sales [i - 1]:
        cont += 1

print("Дней прироста:", count)