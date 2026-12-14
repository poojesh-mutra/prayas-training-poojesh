
EMAILS = """asha.kumar@example.com
ravi@@example.com
meera.iyer(at)example.com
john.doe@example
@example.com
priya.nair@example.com
asha kumar@example.com
.sam@example.com"""

valid = 0
invalid = 0

for email in EMAILS.splitlines():

    email = email.strip()

    if "@" not in email:
        print(f"INVALID {email} - missing @")
        invalid += 1
        continue

    if email.count("@") > 1:
        print(f"INVALID {email} - more than one @")
        invalid += 1
        continue

    name, domain = email.split("@")

    if not name:
        print(f"INVALID {email} - empty name part")
        invalid += 1
        continue

    allowed = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._+-"

    if not all(char in allowed for char in name):
        print(f"INVALID {email} - invalid character in name")
        invalid += 1
        continue

    if "." not in domain:
        print(f"INVALID {email} - domain has no dot")
        invalid += 1
        continue

    print(f"VALID {email}")
    valid += 1

print(f"Valid: {valid} | Invalid: {invalid}")
