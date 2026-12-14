
RAW_ROWS = """  asha   KUMAR | +91 98765 43210 | a.kumar (at) example . com
RAVI;; sharma | 098765-43211 | ravi.sharma@example.com
   meera IYER | 98765 4321 | meera.iyer at example.com
john   doe|  +1 (555) 010-2030 |John.Doe@Example.COM
"""

print("#  NAME                PHONE          EMAIL")
print("-" * 75)

rows = RAW_ROWS.strip().split("\n")

for index, row in enumerate(rows, start=1):

    # Split each record into name, phone and email
    name, phone, email = row.split("|")

    # Clean name
    name = name.replace(";", "")
    name = " ".join(name.split()).title()

    # Clean phone
    digits = ""
    for char in phone:
        if char.isdigit():
            digits += char

    if len(digits) == 12 and digits.startswith("91"):
        digits = digits[2:]
    elif len(digits) == 11 and digits[0] in "01":
        digits = digits[1:]

    if len(digits) != 10:
        digits = "INVALID"

    # Clean email
    email = email.lower()
    email = email.replace("(at)", "@")
    email = email.replace(" at ", "@")
    email = email.replace(" ", "")

    # Print aligned table
    print(f"{index:<3} {name:<20} {digits:<14} {email}")
