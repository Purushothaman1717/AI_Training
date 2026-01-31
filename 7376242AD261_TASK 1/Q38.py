n = int(input("Enter a number: "))

count = 0
i = 1

while i <= n:
    if n % i == 0:
        count += 1
    i += 1

print("Count of factors:", count)
