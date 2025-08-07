import random

# Define sets of characters for different password categories
lowercase_letters = "kdfjkshqwertyuiopsasdfghjklkmnbvcxzsawertyuioplkjhgcv1234567890987654323"
uppercase_letters = lowercase_letters.upper()
digits = str(random.randint(123456788,73127883217))
symbols = "!$?%^&(()*)^&^&^%$%#$@#&**((*^%$#@$%^%@!@#$%^&*()))"

# Combine all character sets
all_chars = lowercase_letters + uppercase_letters + digits + symbols

# Set password length
password_length = 20

# Generate a random password
password = "".join(random.sample(all_chars, password_length))

# Print the generated password
print(password)