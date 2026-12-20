n = int(input())
tickets = [input() for _ in range(n)]

called = tickets.pop(0)
print("Вызван:", called)
print(tickets)