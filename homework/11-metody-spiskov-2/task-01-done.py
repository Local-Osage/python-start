n = int(input())
answers = [input() for _ in range(n)]

removed = answers.pop()
print("Убрано:", removed)
print(answers)