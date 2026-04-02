# Import required modules
import random
import string

# Take user input for password length
length = int(input("Enter password length: "))

# Define all possible characters
letters = string.ascii_letters      # a-z and A-Z
digits = string.digits              # 0-9
symbols = string.punctuation        # special characters like !@#$

# Combine all characters
all_characters = letters + digits + symbols

# Generate password using random choices
password = ''.join(random.choice(all_characters) for i in range(length))

# Display the generated password
print("Your generated password is:", password)