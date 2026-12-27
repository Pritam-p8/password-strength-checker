import string

password = input("Enter the password: ")

upper_case = any([1 if c in string.ascii_uppercase else 0 for c in password])
lower_case = any([1 if c in string.ascii_lowercase else 0 for c in password])
special = any([1 if c in string.punctuation else 0 for c in password])
digits = any([1 if c in string.digits else 0 for c in password])

characters = [upper_case, lower_case, special, digits]

length = len(password)

with open("common.txt", "r", encoding="utf-8", errors="ignore") as f:
    common = f.read().splitlines()

if password in common:
    print("Password was found in a common list. Score: 0 / 7")
    exit()

score = 0

if length > 8:
    score += 1
if length > 12:
    score += 1
if length > 17:
    score += 1
if length > 20:
    score += 1

print(f"Password length is {length}, adding {score} points.")

char_types = sum(characters)

if char_types > 1:
    score += 1
if char_types > 2:
    score += 1
if char_types > 3:
    score += 1

print(
    f"Password has {char_types} different character types, "
    f"adding {max(char_types - 1, 0)} points."
)

if score < 4:
    print(f"The password is quite weak. Score: {score} / 7")
elif score == 4:
    print(f"The password is okay. Score: {score} / 7")
elif 4 < score < 6:
    print(f"The password is pretty good. Score: {score} / 7")
else:
    print(f"The password is strong. Score: {score} / 7")