n = int(input("Number: "))

eve_total = 0
odd_total = 0
n = abs(n)

while n!=0:
    d = n%10
    if d%2==0:
        eve_total+=1
    else:
        odd_total+=1

    n//=10    

print(eve_total)
print(odd_total)            