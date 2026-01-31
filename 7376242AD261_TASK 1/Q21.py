ang1 = int(input("Angle:"))
ang2 = int(input("Angle:"))
ang3 = int(input("Angle:"))

sum = ang1+ang2+ang3

if (sum == 180 ) and (ang1>0 and ang2>0 and ang3 >0):
    print("Valid triangle")
else:
    print("invalid triangle")    
