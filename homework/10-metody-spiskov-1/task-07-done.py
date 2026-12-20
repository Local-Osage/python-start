n1 = int(input())
branch1 = [int(input()) for _ in range(n1)]

n2 = int(input())
branch2 = [int(input()) for _ in range(n2)]

total_list = branch1 + branch2
print(total_list)
print("Всего:", len(total_list))