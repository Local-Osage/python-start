requests = [int(input()) for _ in range(6)]
count = 0
for i in range(1, len(requests)):
    if requests[i] == requests[i - 1]:
        count += 1

print("Повторов подряд:", count)