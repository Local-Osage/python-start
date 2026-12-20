warehouse = [101, 102, 103]
n = int(input())

new_boxes = []
for _ in range(n):
    new_boxes.append(int(input()))

warehouse.extend(new_boxes)
print(warehouse)