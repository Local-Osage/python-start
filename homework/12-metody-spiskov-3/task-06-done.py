n = int(input())
journal = [int(input()) for _ in range(n)]

start = int(input())
end = int(input())

del journal[start:end - 1:end]
print(journal)