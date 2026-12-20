data = input()

even_days = slice(None, None, 2)
reserve_days = slice(None, None, -1)

print("Через день:", data[even_days])
print("С Конца:", data[reserve_days])