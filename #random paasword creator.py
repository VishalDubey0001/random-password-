#random paasword creator
import random
import string

password_length = 6
char_values = string.ascii_letters + string.digits + string.punctuation

password = ""
for i in range(password_length):
    password += random.choice(char_values)

print(f"Your random password: {password}")