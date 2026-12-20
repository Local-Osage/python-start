n = int(input())
temps = [int(input()) for _ in range(n)]

if any(t > 30 for t in temps):
    print("Жара была")
else:
    print("Жары не былоо")