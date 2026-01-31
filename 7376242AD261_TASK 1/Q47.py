n = int(input("Enter a number: "))
original = n
sum = 0

while n > 0:
    sum += n % 10
    n //= 10

if original % sum == 0:
    print("Harshad Number")
else:
    print("Not a Harshad Number")
