balance = 10000

withdrawal_amount = float(input("Enter withdrawal amount: "))

if withdrawal_amount > 0:
    if withdrawal_amount <= balance:
        print("Withdrawal successful")
    else:
        print("Insufficient balance")
else:
    print("Invalid amount")