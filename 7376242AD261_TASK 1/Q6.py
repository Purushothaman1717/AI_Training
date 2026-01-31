shape = input("Enter the shape(rectangle,circle)")

if shape == 'rectangle':
    leng = int(input("length:"))
    breadth = int(input("breadth:"))
    area = leng * breadth
    perimeter = 2(leng + breadth)
elif shape == 'circle':
    num = int(input("Enter value:"))
    area = num*num
    perimeter = 2*3.14*num 

print(area)
print(perimeter)       
