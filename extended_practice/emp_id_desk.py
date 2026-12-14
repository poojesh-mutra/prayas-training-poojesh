
print("=== BBI Employee ID Desk (v1) ===")

checked = 0
valid = 0
invalid = 0

while True:
    emp_id = input("Employee ID (or 'quit' to finish): ")

    if emp_id.lower() == "quit":
        break

    checked += 1

    if len(emp_id) != 8:
        print("INVALID: must be exactly 8 characters")
        invalid += 1

    elif not emp_id.startswith("EMP"):
        print("INVALID: must start with EMP")
        invalid += 1

    elif not emp_id[3:].isdigit():
        print("INVALID: last 5 characters must be digits")
        invalid += 1

    else:
        print(f"VALID: {emp_id}")
        valid += 1

print()
print(f"Checked: {checked} | Valid: {valid} | Invalid: {invalid}")
print("Goodbye!")
