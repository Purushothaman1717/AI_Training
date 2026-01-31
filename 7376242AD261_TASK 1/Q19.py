balance = int(input("Enter balance: "))
withdraw = int(input("Enter withdrawal amount: "))

if withdraw % 100 != 0:
    print("Rejected: Amount must be multiple of 100")
elif withdraw > balance:
    print("Rejected: Insufficient balance")
elif balance - withdraw < 500:
    print("Rejected: Minimum balance of 500 must be maintained")
else:
    print("Withdrawal successful")
