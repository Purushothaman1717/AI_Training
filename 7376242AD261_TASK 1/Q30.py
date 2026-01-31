n = int(input("Number: "))

total = 1
n = abs(n)

while n!=0:
    digit = n%10
    total*=digit
    n//=10
print(total)    