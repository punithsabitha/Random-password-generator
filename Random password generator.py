import random
import string

# Take password length as input
length = int(input("Enter the desired password length: "))

# Define possible characters
characters = string.ascii_lowercase + string.ascii_uppercase + string.digits + string.punctuation

# Generate random password
password = ''.join(random.choice(characters) for _ in range(length))

# Display the password
print("Your random password is:", password)
