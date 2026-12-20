n = int(input())
a = [int(input()) for _ in range(n)]
new_num = int(input())

b = a.copy()
c = a

print("a == b:", a == b)
print("a is b:", a is b)
print("a is c:", a is c)

c.append(new_num)

print("a:", a)
print("b:", b)
print("a == b:", a == b)