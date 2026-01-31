ang1 = int(input("ang1: "))
ang2 = int(input("ang2: "))
ang3 = int(input("ang3: "))

if ang1 == ang2 == ang3 :
    print("Equilateral triangle")
elif ang1==ang2 or ang2==ang3 or ang1==ang3:
    print("Isosceles triangle")
else:
    print("Scalene triangle")        