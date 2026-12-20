n = int(input())
answers = [input() for _ in range(n)]

for i, ans in enumerate(answers, start=1):
    if ans:
        print(f"Первый Ответ {i}: {ans}")
        break
else:
    print("Ответов нет")