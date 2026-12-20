start = int(input())
stop = int(input())
step = int(input())

s = slice(start, stop, step)

print("start:", s.start)
print("stop:", s.stop)
print("step:", s.step)
print(list(range(10))[s])