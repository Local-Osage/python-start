n = int(input())
results = [int(input()) for _ in range(n)]

best = sorted(results, reverse=True)[:3]
print("Лучшие результаты:", best)
print("Исходный:", results)