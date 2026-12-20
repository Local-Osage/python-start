n = int(input())
marks = [int(input()) for _ in range(n)]

if marks and marks[0] == "срочно":
    print("Начать со срочного")
else:
    print("Обычная очередь")