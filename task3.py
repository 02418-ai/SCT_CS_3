import re

COMMON_PASSWORDS = [
    "password", "123456", "12345678", "qwerty",
    "admin", "letmein", "welcome", "iloveyou"
]

def assess_password_strength(password):
    score = 0
    feedback = []

    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Add at least one digit")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Add at least one special character")

    if password.lower() in COMMON_PASSWORDS:
        score = 0
        feedback.append("Password is too common")

    if re.search(r"(.)\1{2,}", password):
        feedback.append("Avoid repeated characters")
        score -= 1

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Moderate"
    else:
        strength = "Strong"

    return strength, score, feedback

password = input("Enter password to assess: ")
strength, score, feedback = assess_password_strength(password)

print("\nPassword Strength:", strength)
print("Score:", score)

if feedback:
    print("Suggestions:")
    for tip in feedback:
        print("-", tip)
else:
    print("Your password meets strong security standards.")
