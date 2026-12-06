name = input("Enter your name: ")
score = int(input("Enter your exam score: "))

print("Student:", name)

if score < 0 or score > 100:
    print("Invalid score")

elif score >= 70:
    print("Grade: A")
    print("Excellent performance!")

elif score >= 60:
    print("Grade: B")
    print("Very good performance!")

elif score >= 50:
    print("Grade: C")
    print("Good performance!")

elif score >= 45:
    print("Grade: D")
    print("Fair performance!")

else:
    print("Grade: F")
    print("You failed.")