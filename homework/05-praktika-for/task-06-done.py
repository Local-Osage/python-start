code = input()
count = 0
for char in code:
    if int(char) > 6:
        count += 1
print("Цифр больше 6:", count)