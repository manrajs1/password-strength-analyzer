# Password Strength Analyzer
# This program evaluates password strength using a scoring system based on:
# - Length (weighted more heavily)
# - Character variety (uppercase, lowercase, digits, special characters)
# It also provides suggestions to improve weak passwords.

password = input("Enter your password: ")

def password_length_points(password):
    length = len(password)
    if length < 8:
        return 0
    elif 8 <= length <= 11:
        return 1
    elif 12 <= length <= 15:
        return 2
    else:
        return 3


def has_uppercase(password):
    for ch in password:
        if ch.isupper():
            return True
    return False


def has_lowercase(password):
    for ch in password:
        if ch.islower():
            return True
    return False


def has_digit(password):
    for ch in password:
        if ch.isdigit():
            return True
    return False


def has_special_character(password):
    for ch in password:
        if not ch.isalnum() and not ch.isspace():
            return True
    return False


def calculate_score(password):
    score = password_length_points(password)

    if has_uppercase(password):
        score += 1
    if has_lowercase(password):
        score += 1
    if has_digit(password):
        score += 1
    if has_special_character(password):
        score += 1

    return score


def get_strength_label(score):
    if score <= 2:
        return "Very Weak"
    elif score <= 4:
        return "Weak"
    elif score <= 6:
        return "Moderate"
    else:
        return "Strong"


def get_suggestions(password):
    suggestions = []

    if len(password) < 8:
        suggestions.append("Use at least 12–16 characters for better security")
    if not has_uppercase(password):
        suggestions.append("Add at least one uppercase letter")
    if not has_lowercase(password):
        suggestions.append("Add at least one lowercase letter")
    if not has_digit(password):
        suggestions.append("Include at least one number")
    if not has_special_character(password):
        suggestions.append("Include at least one special character (e.g., @, #, $)")

    return suggestions


# ---- MAIN EXECUTION ----

length = len(password)

upper = has_uppercase(password)
lower = has_lowercase(password)
digit = has_digit(password)
special = has_special_character(password)

score = calculate_score(password)
strength = get_strength_label(score)
suggestions = get_suggestions(password)

print("\n--- Password Analysis ---")
print("Length:", length)
print("Has uppercase:", upper)
print("Has lowercase:", lower)
print("Has digit:", digit)
print("Has special character:", special)

print("\nScore:", score)
print("Strength:", strength)

print("\nSuggestions:")
if not suggestions:
    print("✔ Password looks strong")
else:
    for item in suggestions:
        print("-", item)