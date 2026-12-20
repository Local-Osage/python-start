scores = [int(input()) for _ in range(5)]
middle = scores[1:-1]
avg = sum(middle) / len(middle)
print(f"Итоговая Оценка: {avg:.2f}")