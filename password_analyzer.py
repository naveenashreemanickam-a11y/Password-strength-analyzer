import re

def check_password_strength(password):
    score = 0

    # Length Check
    if len(password) >= 8:
        score += 1

    # Uppercase Letter Check
    if re.search(r"[A-Z]", password):
        score += 1

    # Lowercase Letter Check
    if re.search(r"[a-z]", password):
        score += 1

    # Number Check
    if re.search(r"[0-9]", password):
        score += 1

    # Special Character Check
    if re.search(r"[!@#$%^&*()_+=<>?/]", password):
        score += 1

    # Determine Strength
    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"

def suggest_password(password):
    suggestion = password

    if not re.search(r"[A-Z]", suggestion):
        suggestion += "A"

    if not re.search(r"[a-z]", suggestion):
        suggestion += "a"

    if not re.search(r"[0-9]", suggestion):
        suggestion += "1"

    if not re.search(r"[!@#$%^&*]", suggestion):
        suggestion += "@"

    if len(suggestion) < 12:
        suggestion += "2026"

    return suggestion


# Main Program
print("===== PASSWORD STRENGTH ANALYZER =====")

password = input("Enter Password: ")

strength = check_password_strength(password)

print("\nPassword Strength:", strength)

if strength != "Strong":
    print("Suggested Strong Password:", suggest_password(password))
else:
    print("Your password is already strong!")