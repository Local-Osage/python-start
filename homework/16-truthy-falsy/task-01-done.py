n = int(input())
clients = [int(input()) for _ in range(n)]

if clients:
    print("Первого обслужат:", clients[0])
else:
    print("Очередь пуста")