
score = input("Score: ")

if score.isdigit():
    score = int(score)

    if score < 0 or score > 100:
        print("Please enter a whole number 0-100")
    else:
        if score >= 90:
            grade = "A"
        elif score >= 75:
            grade = "B"
        elif score >= 60:
            grade = "C"
        else:
            grade = "F"

        result = "pass" if score >= 60 else "fail"

        print(f"Grade: {grade} ({result})")

else:
    print("Please enter a whole number 0-100")
