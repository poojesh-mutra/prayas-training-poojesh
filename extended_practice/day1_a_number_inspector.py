text = input("Enter a whole number: ").strip()

if text.startswith("-"):
    digits = text[1:]
else:
    digits = text

if not digits.isdigit():
    print(f"'{text}' is not a whole number.")
else:
    number = int(text)

    if number > 0:
        sign = "positive"
    elif number < 0:
        sign = "negative"
    else:
        sign = "zero"

    if number % 2 == 0:
        kind = "even"
    else:
        kind = "odd"

    print(f"{number} is {sign} and {kind}.")
    print("Absolute value:", abs(number))
    print("Number of digits:", len(digits))