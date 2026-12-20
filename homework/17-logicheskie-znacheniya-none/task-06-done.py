n = int(input())
numbers = [int(input()) for _ in range(n)]

first_negative = next((x for x in numbers if x < 0), None)

if first_negative is not None:
    print("Первое отрицательное число:", first_negative)
else:
    print("Отрицательных чисел нет")