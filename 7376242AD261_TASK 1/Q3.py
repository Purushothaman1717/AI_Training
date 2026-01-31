princi = int(input("Enter principle: "))
rate = int(input("Enter rate: "))
tenure = int(input("Enter tenure: "))

compound_interest = princi *(1+rate/100)**tenure - princi

print(compound_interest)