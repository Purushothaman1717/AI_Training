units = float(input("units consumed:"))

if units <= 100:
    charge = 0
elif units <= 300:
    charge = (units - 100)*2
    if units > 200:
        charge = 50 + (units - 100)*2
else:
    charge = 100 + (200*2) + ((units - 300)*5)
print(f"total charge:{charge:.2f}") 