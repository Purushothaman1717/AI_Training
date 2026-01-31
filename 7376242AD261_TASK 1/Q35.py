n = int(input("Enter a number: "))

if n <= 1:
    print("Not prime")
else:
    i = 2
    is_prime = True

    while i < n:
        if n % i == 0:
            is_prime = False
            break
        i += 1   

    if is_prime:
        print("Prime")
    else:
        print("Not prime")
