n = int(input("Enter number: "))

rev = 0
n = abs(n)

while n!=0:
    digit = n%10
    rev = rev*10 + digit
    n//=10
print(rev)    