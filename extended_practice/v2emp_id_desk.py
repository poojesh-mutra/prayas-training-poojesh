
print("=== BBI Employee ID Desk (v2) ===")

checked = 0
valid = 0
invalid = 0

while True:
    employee_id = input("Employee ID (or 'quit' to finish): ").strip()

    if employee_id.lower() == "quit":
        break

    checked += 1

    # Convert ID to uppercase
    employee_id = employee_id.upper()

    errors = []

    # Validation rules
    if len(employee_id) != 8:
        errors.append("must be exactly 8 characters")

    if not employee_id.startswith("EMP"):
        errors.append("must start with EMP")

    if not employee_id[3:].isdigit():
        errors.append("last 5 characters must be digits")

    if errors:
        invalid += 1
        print("INVALID: " + " - ".join(errors))

    else:
        valid += 1

        department = employee_id[3:5]
        serial = employee_id[5:8]

        formatted_id = f"EMP-{department}-{serial}"

        print(f"VALID: {employee_id} -> {formatted_id} (department {department})")

# Summary
print(f"Checked: {checked} | Valid: {valid} | Invalid: {invalid}")

if checked > 0:
    valid_rate = (valid / checked) * 100
else:
    valid_rate = 0

print(f"Valid rate: {valid_rate:.1f}%")
print("Goodbye!")
