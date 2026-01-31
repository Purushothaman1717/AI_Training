a = int(input("num:"))
b = int(input("num"))
c = int(input("num"))

if a == 0:
    print("Not a quadratic equation")
else:
    root = (b**2) - (4*a*c)
    if root > 0:
       print("real & distinct")
    elif root < 0:
       print(" imaginary")
    else:
       print("Real and equal")    

