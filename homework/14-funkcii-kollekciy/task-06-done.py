n = int(input())
stops = [input() for _ in range(n)]

print(" - ".join(stops))
print(" - ".join(stops[::-1]))