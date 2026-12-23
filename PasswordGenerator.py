import secrets
import string

# Build a pool of letters, numbers and symbols.
characters = string.ascii_letters + string.digits + "!@#$%&*"

# Start with an empty password.
length = 40
password = ""

# Pick and add one character each time through the loop.
for step in range(length):
    character = secrets.choice(characters)
    password += character

# Show the password once the loop is finished.
print(password)
