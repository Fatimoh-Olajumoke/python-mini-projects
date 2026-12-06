registered = input("Is the student registered? (True/False): ")

if registered == "True":
    score = int(input("Enter your score: "))

    if score >= 50:
        print("You passed.")
    else:
        print("You failed.")

else:
    print("Student is not registered.")