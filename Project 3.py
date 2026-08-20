import random
import string

length = int(input("Enter password length (minimum 8): "))

if length < 8:
    print("Password length must be at least 8.")
else:
    uppercase = random.choice(string.ascii_uppercase)
    lowercase = random.choice(string.ascii_lowercase)
    digit = random.choice(string.digits)
    special = random.choice("!@#$%^&*")

    remaining = ""

    characters = (
        string.ascii_letters +
        string.digits +
        "!@#$%^&*"
    )

    for i in range(length - 8):
        remaining += random.choice(characters)

    password = uppercase + lowercase + digit + special + remaining

    # Shuffle the password
    password = list(password)
    random.shuffle(password)
    password = "".join(password)

    print("Generated Password:", password)