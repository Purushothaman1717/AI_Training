n = int(input("Number: "))

total = 0
n = abs(n)

while n!=0:
    digit = n%10
    total+=digit
    n//=10
print(total)    