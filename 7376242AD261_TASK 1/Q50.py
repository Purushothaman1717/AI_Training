n = int(input("Enter number: "))
d = int(input("Enter digit to count: "))

count = 0

while n > 0:
    digit = n % 10

    if digit == d:
        count += 1

    n //= 10

print("Count =", count)
