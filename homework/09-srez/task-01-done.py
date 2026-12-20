date = int(input())
year = slice(0, 4)
month = slice(4, 6)
day = slice(6, 8)

print(f"{date[day]}.{date[month]}.{date[year]}")