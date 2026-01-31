a = int(input("Enter base: "))
b = int(input("Enter power: "))

result = 1
i = 1

while i <= b:
    result *= a
    i += 1

print("Result =", result)
