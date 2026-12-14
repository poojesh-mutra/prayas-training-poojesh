
# 1. Clean a name
def clean_name(raw):
    """Remove extra spaces and convert the name to title case."""
    return " ".join(raw.split()).title()


# 2. Check palindrome
def is_palindrome(text):
    """Check whether text is a palindrome, ignoring spaces and case."""
    text = text.replace(" ", "").lower()
    if text == text[::-1]:
        return True
    else:
        return False


# 3. Mask email
def mask_email(email):
    """Hide the email username except for its first character."""
    position = email.find("@")

    if position == -1:
        return email

    return email[0] + "***" + email[position:]


# Get input from the user
name = input("Enter your name: ")
text = input("Enter a word or sentence: ")
email = input("Enter your email: ")

print("Clean name:", clean_name(name))
print("Is palindrome:", is_palindrome(text))
print("Masked email:", mask_email(email))
