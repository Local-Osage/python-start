items = []

while True:
    item = input()
    if item == "хватит":
        break
    items.append(item)

print(items)
print("Товаров:", len(items))