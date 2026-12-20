n = int(input())

start_slice = slice(0, 5)
end_slice = slice(-6, 11)
room_slice = slice(12, None)

for _ in range(n):
    line = input()
    start = line[start_slice]
    end = line[end_slice]
    room = line[room_slice]
    print(f"{room}: начало {start}, конец {end}")