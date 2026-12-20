basket = []
while True:
    item = input()
    if item == "конец":
        break
    basket.append(item)

print(basket)
basket.clear()
print(basket)