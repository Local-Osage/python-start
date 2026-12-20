balance = int(input())
n = int(input())
operations = [int(input()) for _ in range(n)]

balance += sum(operations)
print("Итоговый баланс:", balance)