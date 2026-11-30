# password strength checker

import re
import getpass
# password strength check conditions:
# min 8 chars, digit, uppercase, lowercase, special character

def check_password_strength(password):
    if len(password) < 8:  # length of password
        return "weak: password must be at least 8 characters"

    if not any(char.isdigit() for char in password):
        return "weak: password must contain a digit"

    if not any(char.isupper() for char in password):
        return "weak: password must contain an uppercase character"

    if not any(char.islower() for char in password):
        return "weak: password must contain a lowercase character"

    if not re.search(r'[!@#$%^&*()_+{}:"<>?]', password):
        return "Medium: password must contain a special character"

    return "strong: your password is secure!"


def password_checker():
    print("welcome to the password strength checker")

    while True:
        password = getpass.getpass("Enter your password (or type 'exit' to quit): ")

        if password.lower() == 'exit':
            print("Thank you for using this tool")
            break

        result = check_password_strength(password)
        print(result)


password_checker()
