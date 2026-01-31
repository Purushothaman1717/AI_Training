num = int(input("Enter num: "))
total = 0
for i in range(0,num+1):
    if i%2==0:
        total+=i

print(total)