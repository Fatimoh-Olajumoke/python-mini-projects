age = int(input("Enter your age:"))

if age >= 16:
    score = int(input("Enter your exam score:"))

    if score >= 50:
        print("Eligible for admission")
    else:
        print("Score too low")

else:
    print("You are too young")