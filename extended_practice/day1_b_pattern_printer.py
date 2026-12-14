
pattern = input("Pattern (triangle/inverted/diamond): ").lower()
rows = input("Rows (1-20): ")

if not rows.isdigit() or int(rows) < 1 or int(rows) > 20:
    print("Please enter a whole number 1-20.")

else:
    rows = int(rows)

    if pattern == "triangle":
        for i in range(1, rows + 1):
            print("*" * (2 * i - 1))

    elif pattern == "inverted":
        for i in range(rows, 0, -1):
            print("*" * (2 * i - 1))

    elif pattern == "diamond":
        for i in range(1, rows + 1):
            print(" " * (rows - i) + "*" * (2 * i - 1))

        for i in range(rows - 1, 0, -1):
            print(" " * (rows - i) + "*" * (2 * i - 1))

    else:
        print(f"Unknown pattern: {pattern}")
