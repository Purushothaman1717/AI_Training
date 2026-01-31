days = int(input("Input total days:"))

year = days // 365
week = days // 7
rem_days = days % 7

print(f"{year}year {week}weeks {rem_days}days")
