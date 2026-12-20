n = int(input())
min_temp = None
min_day = 0

for day in range(1, n + 1):
    temp = int(input())
    if min_temp is None or temp < min_temp:
        min_temp = temp
        min_day = day
print(f"Холоднее всего: {min_temp} (день {min_day})")