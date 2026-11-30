import re
import math
import string

password = input("Enter your password: ")
score = 0
suggestions = []

if len(password) >= 8:
    score = score +1
else:
    suggestions.append("Use at least 8 characters.")

if re.search(r"[A-Z]", password):
    score = score +1
else:
    suggestions.append("Add uppercase letters.")

if re.search(r"[a-z]", password):
    score = score +1
else:
    suggestions.append("Add lowercase letters.")

if re.search(r"[0-9]", password):
    score = score +1
else:
    suggestions.append("Add numbers.")

if re.search(r"[^A-Za-z0-9]", password):
    score = score +1
else:
    suggestions.append("Add special characters.")
common_passwords = [
    "qwerty123456",
    "123456",
    "12345678",
    "qwerty",
    "00000000",
    "password123",
    "username123"
]

if password.lower() in common_passwords:
    score = 0
    suggestions.append("Avoid commonly used passwords.")

if score <= 2:
    strength = "Weak"
elif score <= 4:
    strength = "Medium"
elif score <= 5:
    strength = "Strong"
else:
    strength = "Very Strong"

character_set = 0

if re.search(r"[a-z]", password):
    character_set = character_set + 26

if re.search(r"[A-Z]", password):
    character_set = character_set + 26

if re.search(r"[0-9]", password):
    character_set = character_set + 10

if re.search(r"[^A-Za-z0-9]", password):
    character_set = character_set + len(string.punctuation)

if character_set > 0:
    entropy = len(password) * math.log2(character_set)
else:
    entropy = 0
guesses = 2 ** entropy

online_speed = 10
offline_speed = 10**3

online_seconds = guesses / (2 * online_speed)
offline_seconds = guesses / (2 * offline_speed)


def convert_time(seconds):
    if seconds < 60:
        return f"{seconds:.2f} seconds"

    minutes = seconds / 60

    if minutes < 60:
        return f"{minutes:.2f} minutes"

    hours = minutes / 60

    if hours < 24:
        return f"{hours:.2f} hours"

    days = hours / 24

    if days < 365:
        return f"{days:.2f} days"

    years = days / 365

    return f"{years:.2f} years"

print("\n====================================")
print("  PASSWORD STRENGTH ANALYZER")
print("====================================")

print("Password Strength :", strength)
print("Security Score    :", score)
print("Password Entropy  :", round(entropy, 2), "bits")

print("\nEstimated Crack Time")
print("-----------------------------")
print("Online Attack     :", convert_time(online_seconds))
print("Offline Attack    :", convert_time(offline_seconds))

print("\nRecommendations")
print("-----------------------------")

if suggestions:
    for suggestion in suggestions:
        print("-", suggestion)
else:
    print("- Your password satisfies the basic security checks.")
